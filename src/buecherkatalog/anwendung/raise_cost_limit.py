"""The owner raises the cost limit of a run (BUCH-7)."""

from decimal import Decimal

from buecherkatalog.anwendung.execute_run import present_cost_limit
from buecherkatalog.kern.model import Role
from buecherkatalog.kern.ports import RefusedError, Repository


def raise_cost_limit(repo: Repository, run_id: int, limit: Decimal, configured: Decimal, role: Role) -> None:
    if role is not Role.OWNER:
        raise RefusedError("Die Kostengrenze erhöht nur die Eigentümerin.")
    if limit <= present_cost_limit(repo, run_id, configured):
        raise RefusedError("Die neue Kostengrenze muss höher sein als die bisherige.")
    repo.set_cost_limit(run_id, limit)
