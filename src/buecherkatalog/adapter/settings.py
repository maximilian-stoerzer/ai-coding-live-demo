"""Configuration from environment variables (architecture section 8, ADR 0007)."""

from collections.abc import Mapping
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from pathlib import Path

from buecherkatalog.adapter.redaction import Redactor
from buecherkatalog.kern.matching import MatchRules, all_words

API_KEY = "ANTHROPIC_API_KEY"
# Every secret the tool may receive; all of them are masked, whether used yet or not.
SECRET_NAMES = (API_KEY, "GOOGLE_BOOKS_API_KEY", "BUCH_STAFF_PASSWORD", "BUCH_OWNER_PASSWORD")


class SettingsError(Exception):
    """An environment variable has a value that cannot be used."""


@dataclass(frozen=True)
class Settings:
    data_dir: Path
    secrets: Mapping[str, str] = field(repr=False)
    match_rules: MatchRules = field(default_factory=MatchRules)

    @property
    def photo_dir(self) -> Path:
        return self.data_dir / "fotos"

    @property
    def database(self) -> Path:
        return self.data_dir / "katalog.sqlite"

    @property
    def api_key(self) -> str | None:
        return self.secrets.get(API_KEY)

    @property
    def redact(self) -> Redactor:
        return Redactor(self.secrets.values())


def load_settings(env: Mapping[str, str]) -> Settings:
    secrets = {name: value for name in SECRET_NAMES if (value := env.get(name, "").strip())}
    return Settings(
        data_dir=Path(env.get("BUCH_DATA_DIR", "daten")), secrets=secrets, match_rules=_match_rules(env)
    )


def _match_rules(env: Mapping[str, str]) -> MatchRules:
    default = MatchRules()
    stopwords = env.get("BUCH_STOPWORDS")
    aliases = env.get("BUCH_PUBLISHER_ALIASES")
    return MatchRules(
        title_weight=Fraction(_number(env, "BUCH_TITLE_WEIGHT", "0.7", maximum=1)),
        tie_distance=_number(env, "BUCH_TIE_DISTANCE", "0.1", maximum=1),
        stopwords=default.stopwords if stopwords is None else frozenset(all_words(stopwords)),
        publisher_aliases=default.publisher_aliases if aliases is None else _groups(aliases),
    )


def _groups(text: str) -> tuple[tuple[str, ...], ...]:
    """'DK=Dorling Kindersley;A=B' names two groups of publishers with the same meaning."""
    groups = (tuple(name.strip() for name in group.split("=") if name.strip()) for group in text.split(";"))
    return tuple(names for names in groups if names)


def _number(env: Mapping[str, str], name: str, default: str, *, maximum: int) -> Decimal:
    text = env.get(name, "").strip() or default
    try:
        value = Decimal(text.replace(",", "."))
    except InvalidOperation:
        value = Decimal("NaN")
    if not (value.is_finite() and 0 <= value <= maximum):
        raise SettingsError(f"{name}: „{text}“ ist keine Zahl von 0 bis {maximum}")
    return value
