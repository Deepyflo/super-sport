from datetime import UTC, datetime


def ensure_aware(value: datetime) -> datetime:
    """Normalise un datetime en UTC (SQLite renvoie des valeurs naïves)."""
    if value.tzinfo is None:
        return value.replace(tzinfo=UTC)
    return value.astimezone(UTC)
