"""Cost of the recognition service (NFR-04, AN-9)."""

from dataclasses import dataclass
from decimal import Decimal

from buecherkatalog.kern.recognition import Usage

_PER_PRICE = 1_000_000


@dataclass(frozen=True, slots=True)
class Prices:
    """The provider bills in US dollars per million tokens."""

    input_usd: Decimal
    output_usd: Decimal
    eur_per_usd: Decimal

    def cost(self, usage: Usage) -> Decimal:
        """Cost in EUR, not rounded."""
        usd = usage.input_tokens * self.input_usd + usage.output_tokens * self.output_usd
        return usd * self.eur_per_usd / _PER_PRICE
