"""Configuration from environment variables (architecture section 8, ADR 0007)."""

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from pathlib import Path

from buecherkatalog.adapter.redaction import Redactor
from buecherkatalog.kern.cost import Prices
from buecherkatalog.kern.matching import MatchRules, all_words
from buecherkatalog.kern.model import Role

API_KEY = "ANTHROPIC_API_KEY"
DEFAULT_MODEL = "claude-sonnet-5-5"
MAX_THREADS = 32
# Every secret the tool may receive; all of them are masked, whether used yet or not.
PASSWORDS = {"BUCH_STAFF_PASSWORD": Role.STAFF, "BUCH_OWNER_PASSWORD": Role.OWNER}
SECRET_NAMES = (API_KEY, "GOOGLE_BOOKS_API_KEY", *PASSWORDS)


class SettingsError(Exception):
    """An environment variable has a value that cannot be used."""


@dataclass(frozen=True)
class Settings:
    data_dir: Path
    secrets: Mapping[str, str] = field(repr=False)
    match_rules: MatchRules
    model: str
    prices: Prices
    cost_limit: Decimal
    """EUR for one run."""
    contact: str
    """Mail address or web page the catalogues may turn to (ADR 0003)."""
    max_photo_bytes: int
    photo_threads: int
    catalog_threads: int
    host: str
    """The name under which the local network reaches the tool; empty for no access (ADR 0008)."""
    tls_certificate: Path | None
    """With the certificates of the issuers, as ACME programs write it."""
    tls_key: Path | None
    caddy: str

    @property
    def photo_dir(self) -> Path:
        return self.data_dir / "fotos"

    @property
    def database(self) -> Path:
        return self.data_dir / "katalog.sqlite"

    @property
    def export_dir(self) -> Path:
        return self.data_dir / "ausgabe"

    @property
    def run_lock(self) -> Path:
        return self.data_dir / "lauf.sperre"

    @property
    def api_key(self) -> str | None:
        return self.secrets.get(API_KEY)

    @property
    def password_problem(self) -> str | None:
        """Why nobody can log in, and so the tool must not be reached from the network."""
        missing = [name for name in PASSWORDS if name not in self.secrets]
        if missing:
            return f"{' und '.join(missing)} nicht gesetzt"
        if len({self.secrets[name] for name in PASSWORDS}) < len(PASSWORDS):
            return f"{' und '.join(PASSWORDS)} sind gleich"
        return None

    @property
    def passwords(self) -> Mapping[Role, str]:
        """Empty unless they can be used."""
        return {} if self.password_problem else {role: self.secrets[name] for name, role in PASSWORDS.items()}

    @property
    def redact(self) -> Redactor:
        return Redactor(self.secrets.values())


def load_settings(env: Mapping[str, str]) -> Settings:
    secrets = {name: value for name in SECRET_NAMES if (value := env.get(name, "").strip())}
    return Settings(
        data_dir=Path(env.get("BUCH_DATA_DIR", "daten")),
        secrets=secrets,
        match_rules=_match_rules(env),
        model=env.get("BUCH_MODEL", "").strip() or DEFAULT_MODEL,
        prices=Prices(
            input_usd=_number(env, "BUCH_PRICE_INPUT_USD", "2"),
            output_usd=_number(env, "BUCH_PRICE_OUTPUT_USD", "10"),
            eur_per_usd=_number(env, "BUCH_EUR_PER_USD", "1"),
        ),
        cost_limit=_number(env, "BUCH_COST_LIMIT_EUR", "100"),
        contact=_header_text(env.get("BUCH_CONTACT", "")),
        max_photo_bytes=int(_number(env, "BUCH_MAX_PHOTO_MB", "50") * 1_000_000),
        photo_threads=_count(env, "BUCH_PHOTO_THREADS", "4"),
        catalog_threads=_count(env, "BUCH_CATALOG_THREADS", "8"),
        host=_host(env.get("BUCH_HOST", "")),
        tls_certificate=_path(env, "BUCH_TLS_CERT"),
        tls_key=_path(env, "BUCH_TLS_KEY"),
        caddy=env.get("BUCH_CADDY", "").strip() or "caddy",
    )


def _host(text: str) -> str:
    host = text.strip().lower()
    if host and not re.fullmatch(r"[a-z0-9-]+(\.[a-z0-9-]+)+", host):
        raise SettingsError(f"BUCH_HOST: „{host}“ ist kein vollständiger Name wie katalog.example.org")
    return host


def _path(env: Mapping[str, str], name: str) -> Path | None:
    text = env.get(name, "").strip()
    return Path(text).absolute() if text else None


def _header_text(text: str) -> str:
    """Only what an HTTP header may contain."""
    return "".join(char for char in text if char.isascii() and char.isprintable()).strip()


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


def _count(env: Mapping[str, str], name: str, default: str) -> int:
    value = _number(env, name, default, maximum=MAX_THREADS)
    if value < 1 or value != int(value):
        raise SettingsError(f"{name}: „{value}“ ist keine ganze Zahl von 1 bis {MAX_THREADS}")
    return int(value)


def _number(env: Mapping[str, str], name: str, default: str, *, maximum: int = 1_000_000) -> Decimal:
    text = env.get(name, "").strip() or default
    try:
        value = Decimal(text.replace(",", "."))
    except InvalidOperation:
        value = Decimal("NaN")
    if not (value.is_finite() and 0 <= value <= maximum):
        raise SettingsError(f"{name}: „{text}“ ist keine Zahl von 0 bis {maximum}")
    return value
