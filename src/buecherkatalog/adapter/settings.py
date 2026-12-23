"""Configuration from environment variables (architecture section 8, ADR 0007)."""

from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path

from buecherkatalog.adapter.redaction import Redactor

API_KEY = "ANTHROPIC_API_KEY"
# Every secret the tool may receive; all of them are masked, whether used yet or not.
SECRET_NAMES = (API_KEY, "GOOGLE_BOOKS_API_KEY", "BUCH_STAFF_PASSWORD", "BUCH_OWNER_PASSWORD")


@dataclass(frozen=True)
class Settings:
    data_dir: Path
    secrets: Mapping[str, str] = field(repr=False)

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
    return Settings(data_dir=Path(env.get("BUCH_DATA_DIR", "daten")), secrets=secrets)
