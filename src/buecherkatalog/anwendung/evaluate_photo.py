"""Evaluate one shelf photo (BUCH-2)."""

from buecherkatalog.kern.model import Photo
from buecherkatalog.kern.ports import AnswerStore, Recognizer, Repository
from buecherkatalog.kern.recognition import Answer, AnswerNotStoredError, RecognitionError


def obtain_answer(photo: Photo, recognizer: Recognizer, store: AnswerStore) -> Answer:
    """Stored answer of the photo, or a new one from the service, stored before anything else happens.

    Raises UnusablePhotoError, RecognitionError or AnswerNotStoredError.
    Touches no database, so it may run in a worker thread.
    """
    payload = store.load(photo)
    if payload is None:
        payload = recognizer.ask(photo.file)
        try:
            store.save(photo, payload)
        except (OSError, RecognitionError) as error:
            raise AnswerNotStoredError(recognizer.interpret(payload)) from error
    try:
        return recognizer.interpret(payload)
    except RecognitionError:
        store.set_aside(photo)
        raise


def save_result(photo: Photo, answer: Answer, repo: Repository) -> None:
    if answer.failure:
        repo.mark_failed(photo.id, answer.failure)
    elif answer.unusable:
        repo.mark_unusable(photo.id, answer.unusable)
    else:
        repo.save_readings(photo.id, answer.readings)
