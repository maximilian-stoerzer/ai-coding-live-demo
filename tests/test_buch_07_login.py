"""BUCH-7, first part: log in with a password; the encrypted access follows (ADR 0008)."""

from collections.abc import Callable
from dataclasses import replace
from datetime import timedelta
from decimal import Decimal
from pathlib import Path

import pytest
from bench import NOW, Bench, edition, press
from streamlit.testing.v1 import AppTest

from buecherkatalog.adapter.settings import load_settings
from buecherkatalog.anwendung.login import LoginGuard
from buecherkatalog.anwendung.raise_cost_limit import raise_cost_limit
from buecherkatalog.kern.model import Role
from buecherkatalog.kern.ports import RefusedError
from buecherkatalog.ui import cli, login

STAFF, OWNER = "regal-gemeinsam", "regal-eigentuemerin"
ENV = {"BUCH_STAFF_PASSWORD": STAFF, "BUCH_OWNER_PASSWORD": OWNER}


class Clock:
    now = NOW


@pytest.fixture
def clock(monkeypatch: pytest.MonkeyPatch) -> Clock:
    clock = Clock()
    monkeypatch.setattr(login, "_now", lambda: clock.now)
    return clock


@pytest.fixture
def app(
    page: Callable[[str], AppTest], clock: Clock, monkeypatch: pytest.MonkeyPatch
) -> Callable[[], AppTest]:
    """A browser window with the whole interface; passwords are set."""
    for name, value in ENV.items():
        monkeypatch.setenv(name, value)
    monkeypatch.setattr(login, "_device", lambda: "10.0.0.7")
    return lambda: AppTest.from_file(str(cli.APP), default_timeout=20).run()


def log_in(window: AppTest, password: str) -> AppTest:
    window.text_input[0].input(password)
    press(window, "Anmelden")
    return window


def shows_login(window: AppTest) -> bool:
    return [field.label for field in window.text_input] == ["Kennwort"]


@pytest.mark.parametrize(("password", "role"), [(STAFF, "Mitarbeiter"), (OWNER, "Eigentümerin")])
def test_ak1_password_opens_the_tool_with_its_role(
    app: Callable[[], AppTest], password: str, role: str
) -> None:
    window = log_in(app(), password)
    assert window.title[0].value == "Fotos und Lauf"
    assert window.caption[0].value == f"Angemeldet: {role}"


def halted_at_the_limit(bench: Bench) -> int:
    bench.add(2)
    bench.services = replace(bench.services, cost_limit=Decimal("0.01"))
    assert bench.run().outcome == "Kostengrenze erreicht"
    run_id = bench.repo.open_run()
    assert run_id is not None
    return run_id


def test_ak2_only_the_owner_raises_the_cost_limit(
    bench: Bench, app: Callable[[], AppTest], monkeypatch: pytest.MonkeyPatch
) -> None:
    run_id = halted_at_the_limit(bench)
    monkeypatch.setenv("BUCH_COST_LIMIT_EUR", "0.01")
    staff = log_in(app(), STAFF)
    staff.number_input[0].set_value(50.0)
    press(staff, "Kostengrenze erhöhen")
    assert "nur die Eigentümerin" in staff.warning[0].value
    assert bench.repo.cost_limit(run_id) is None

    owner = log_in(app(), OWNER)
    owner.number_input[0].set_value(50.0)
    press(owner, "Kostengrenze erhöhen")
    assert "Die Kostengrenze ist erhöht" in owner.success[0].value
    assert bench.repo.cost_limit(run_id) == 50
    assert bench.run().outcome == "beendet"
    assert bench.sent == 2


@pytest.mark.parametrize("limit", ["100", "99.99", "0"])
def test_ak2_the_limit_can_only_be_raised(bench: Bench, limit: str) -> None:
    run_id = halted_at_the_limit(bench)
    with pytest.raises(RefusedError, match="höher"):
        raise_cost_limit(bench.repo, run_id, Decimal(limit), Decimal(100), Role.OWNER)
    assert bench.repo.cost_limit(run_id) is None


def test_ak2_a_raised_limit_holds_for_its_run_only(bench: Bench) -> None:
    run_id = halted_at_the_limit(bench)
    raise_cost_limit(bench.repo, run_id, Decimal(50), Decimal("0.01"), Role.OWNER)
    bench.run()
    bench.add(2, "R013")
    assert bench.run().outcome == "Kostengrenze erreicht"


def test_ak5_without_login_there_is_nothing_but_the_login(bench: Bench, app: Callable[[], AppTest]) -> None:
    bench.add_records([edition(1), edition(2)])
    window = app()
    assert shows_login(window)
    assert [button.label for button in window.button] == ["Anmelden"]
    assert not window.get("image")
    assert not window.sidebar.children


@pytest.mark.parametrize("name", ["erfassen.py", "kontrolle.py"])
def test_ak5_pictures_have_no_address_of_their_own(
    bench: Bench, page: Callable[[str], AppTest], name: str
) -> None:
    bench.add_records([edition(1), edition(2)])
    (image,) = page(name).run().get("image")
    assert image.proto.imgs[0].url.startswith("data:image/jpeg;base64,")


def test_ak6_logout_asks_for_the_password_again(app: Callable[[], AppTest]) -> None:
    window = log_in(app(), STAFF)
    press(window, "Abmelden")
    assert shows_login(window.run())


@pytest.mark.parametrize(
    ("idle", "ended"), [(timedelta(minutes=29, seconds=59), False), (timedelta(minutes=30), True)]
)
def test_ak6_session_ends_after_thirty_minutes_without_input(
    app: Callable[[], AppTest], clock: Clock, idle: timedelta, ended: bool
) -> None:
    window = log_in(app(), STAFF)
    for _ in range(2):  # every input begins the time anew
        clock.now += idle
        window.run()
        assert shows_login(window) is ended
    assert bool(window.info) is ended


def test_ak7_five_wrong_passwords_lock_the_device_for_five_minutes() -> None:
    guard = LoginGuard({Role.STAFF: STAFF, Role.OWNER: OWNER})
    for _ in range(4):
        with pytest.raises(RefusedError, match="falsch"):
            guard.log_in("10.0.0.7", "geraten", NOW)
    with pytest.raises(RefusedError, match="gesperrt"):
        guard.log_in("10.0.0.7", "geraten", NOW)
    with pytest.raises(RefusedError, match="bis 09:05:00 Uhr gesperrt"):
        guard.log_in("10.0.0.7", STAFF, NOW + timedelta(minutes=4, seconds=59))
    assert guard.log_in("10.0.0.8", STAFF, NOW) is Role.STAFF
    assert guard.log_in("10.0.0.7", OWNER, NOW + timedelta(minutes=5)) is Role.OWNER


def test_ak7_counts_only_failures_in_a_row() -> None:
    guard = LoginGuard({Role.STAFF: STAFF, Role.OWNER: OWNER})
    for _ in range(3):
        for _ in range(4):
            with pytest.raises(RefusedError, match="falsch"):
                guard.log_in("10.0.0.7", "", NOW)
        assert guard.log_in("10.0.0.7", STAFF, NOW) is Role.STAFF


def test_ak7_a_new_window_is_locked_as_well_and_no_password_is_logged(
    bench: Bench, app: Callable[[], AppTest]
) -> None:
    window = app()
    for _ in range(5):
        log_in(window, "geratenes-Kennwort")
    assert "gesperrt" in window.error[0].value
    other = log_in(app(), STAFF)
    assert shows_login(other)
    assert "gesperrt" in other.error[0].value
    log = (bench.root / "protokoll.log").read_text(encoding="utf-8")
    assert log.count("login refused") == 6
    assert "geratenes-Kennwort" not in log
    assert STAFF not in log


@pytest.mark.parametrize(
    ("env", "reason"),
    [
        ({}, "BUCH_STAFF_PASSWORD und BUCH_OWNER_PASSWORD nicht gesetzt"),
        ({"BUCH_STAFF_PASSWORD": STAFF}, "BUCH_OWNER_PASSWORD nicht gesetzt"),
        ({"BUCH_OWNER_PASSWORD": OWNER, "BUCH_STAFF_PASSWORD": " "}, "BUCH_STAFF_PASSWORD nicht gesetzt"),
        ({"BUCH_OWNER_PASSWORD": STAFF, "BUCH_STAFF_PASSWORD": STAFF}, "sind gleich"),
    ],
)
def test_ak8_missing_or_equal_passwords_are_named(
    env: dict[str, str], reason: str, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert not load_settings(env).passwords
    assert cli.main(["status"], {**env, "BUCH_DATA_DIR": str(tmp_path)}) == 0
    output = capsys.readouterr().out
    assert "Kein Zugriff aus dem Netz" in output
    assert reason in output
    assert STAFF not in output


def test_ak8_without_passwords_this_computer_works_without_login_and_owner_rights(
    bench: Bench, page: Callable[[str], AppTest], monkeypatch: pytest.MonkeyPatch
) -> None:
    for name in ENV:
        monkeypatch.delenv(name, raising=False)
    halted_at_the_limit(bench)
    window = AppTest.from_file(str(cli.APP), default_timeout=20).run()
    assert window.title[0].value == "Fotos und Lauf"
    window.number_input[0].set_value(500.0)
    press(window, "Kostengrenze erhöhen")
    assert "nur die Eigentümerin" in window.warning[0].value
