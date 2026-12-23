"""Process all new photos in one run and continue an interrupted one (BUCH-5)."""

import logging
from collections import deque
from collections.abc import Callable, Sequence
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from functools import partial
from typing import Any

from buecherkatalog.anwendung.evaluate_photo import obtain_answer, save_result
from buecherkatalog.anwendung.match_spines import save_match, search_catalogs
from buecherkatalog.kern.catalog import SearchResult
from buecherkatalog.kern.cost import Prices
from buecherkatalog.kern.matching import MatchRules
from buecherkatalog.kern.model import Photo, PhotoStatus, RunOutcome, Spine
from buecherkatalog.kern.ports import AnswerStore, Catalog, Recognizer, Repository, RunLock
from buecherkatalog.kern.recognition import Answer, RecognitionError, UnusablePhotoError

log = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class RunServices:
    recognizer: Recognizer
    answers: AnswerStore
    catalogs: Sequence[Catalog]
    rules: MatchRules
    prices: Prices
    cost_limit: Decimal
    """EUR for one run, all its continuations included."""
    photo_threads: int
    catalog_threads: int
    now: Callable[[], datetime]


@dataclass(frozen=True, slots=True)
class Progress:
    finished: int
    total: int
    cost: Decimal


@dataclass(frozen=True, slots=True)
class RunResult:
    outcome: RunOutcome
    progress: Progress
    failures: Sequence[Photo] = ()
    """Photos that are still pending because their last attempt failed."""


def execute_run(
    repo: Repository, services: RunServices, lock: RunLock, on_progress: Callable[[Progress], None]
) -> RunResult:
    """Continue the open run or begin a new one; raises RunActiveError if one is active."""
    with lock.hold():
        spines = repo.unmatched_spines()
        photos = [photo for photo in repo.photos() if photo.status is PhotoStatus.PENDING]
        if not spines and not photos:
            return RunResult(RunOutcome.NOTHING_TO_DO, Progress(0, 0, Decimal(0)))
        run_id = repo.open_run() or repo.add_run()
        part_id = repo.begin_part(run_id, services.now())
        execution = _Execution(repo, services, run_id, part_id, on_progress)
        try:
            outcome = execution.work_off(spines, photos)
        finally:
            execution.shut_down()
        repo.end_part(part_id, services.now(), outcome)
        failures = [photo for photo in repo.photos() if photo.status is PhotoStatus.PENDING and photo.reason]
        return RunResult(outcome, execution.progress(), failures)


class _Execution:
    """Services are asked in worker threads; only the calling thread uses the repository."""

    def __init__(
        self,
        repo: Repository,
        services: RunServices,
        run_id: int,
        part_id: int,
        on_progress: Callable[[Progress], None],
    ) -> None:
        self._repo = repo
        self._services = services
        self._run_id = run_id
        self._part_id = part_id
        self._on_progress = on_progress
        self._photo_pool = ThreadPoolExecutor(services.photo_threads)
        self._catalog_pool = ThreadPoolExecutor(services.catalog_threads)
        self._evaluating = 0
        self._unmatched: deque[Spine] = deque()
        self._matching = 0
        self._waiting: dict[Future[Any], Callable[[], None]] = {}
        """What to do with each result."""

    def shut_down(self) -> None:
        """Photos already sent are paid for, so wait for their answers; they are stored for the next start."""
        self._catalog_pool.shutdown(cancel_futures=True)
        self._photo_pool.shutdown(cancel_futures=True)

    def work_off(self, spines: Sequence[Spine], photos: Sequence[Photo]) -> RunOutcome:
        self._unmatched += spines
        # Photos whose answer is stored cost nothing, so nothing can stop them.
        queue = deque(sorted(photos, key=lambda photo: not self._answered(photo)))
        outcome = RunOutcome.FINISHED
        self._on_progress(self.progress())
        while queue or self._unmatched or self._waiting:
            # Only as many as can be worked on, so that an interruption need not wait for the rest.
            while self._unmatched and self._matching < self._services.catalog_threads:
                self._match(self._unmatched.popleft())
            while queue and self._evaluating < self._services.photo_threads:
                if obstacle := self._obstacle(queue[0]):
                    outcome = obstacle
                    queue.clear()
                else:
                    self._evaluate(queue.popleft())
            for future in wait(self._waiting, return_when=FIRST_COMPLETED).done:
                self._waiting.pop(future)()
        return outcome

    def progress(self) -> Progress:
        photos = [photo for photo in self._repo.photos() if photo.run_id == self._run_id]
        finished = sum(photo.status is not PhotoStatus.PENDING for photo in photos)
        return Progress(finished, len(photos), self._cost())

    def _cost(self) -> Decimal:
        return self._services.prices.cost(self._repo.usage(self._run_id))

    def _answered(self, photo: Photo) -> bool:
        return self._services.answers.has(photo.id)

    def _obstacle(self, photo: Photo) -> RunOutcome | None:
        if self._answered(photo):
            return None
        if not self._services.recognizer.available:
            return RunOutcome.KEY_MISSING
        if self._cost() >= self._services.cost_limit:
            return RunOutcome.LIMIT_REACHED
        return None

    def _evaluate(self, photo: Photo) -> None:
        future = self._photo_pool.submit(
            obtain_answer, photo, self._services.recognizer, self._services.answers
        )
        self._waiting[future] = partial(self._finish_evaluation, photo, future)
        self._evaluating += 1

    def _finish_evaluation(self, photo: Photo, future: Future[Answer]) -> None:
        self._evaluating -= 1
        try:
            answer = future.result()
        except UnusablePhotoError as error:
            self._repo.mark_unusable(photo.id, str(error))
        except RecognitionError as error:
            self._repo.mark_failed(photo.id, str(error))
        except Exception:
            # One photo must not end a run of many hours.
            log.exception("photo %d failed", photo.id)
            self._repo.mark_failed(photo.id, "Unerwarteter Fehler, siehe Protokolldatei")
        else:
            self._repo.record_usage(self._run_id, photo.id, answer.id, answer.usage)
            save_result(photo, answer, self._repo)
            self._unmatched += self._repo.spines(photo.id)
        self._repo.save_progress(self._part_id, self._services.now())
        self._on_progress(self.progress())

    def _match(self, spine: Spine) -> None:
        future = self._catalog_pool.submit(search_catalogs, spine.reading, self._services.catalogs)
        self._waiting[future] = partial(self._finish_match, spine, future)
        self._matching += 1

    def _finish_match(self, spine: Spine, future: Future[SearchResult]) -> None:
        self._matching -= 1
        try:
            result = future.result()
        except Exception:
            log.exception("match of spine %d failed", spine.id)
            result = SearchResult((), complete=False)
        now = self._services.now()
        save_match(spine, result, self._repo, self._services.rules, now)
        self._repo.save_progress(self._part_id, now)
