from pydantic import BaseModel


class DashboardSummary(BaseModel):
    user_xp: int
    user_level: int
    active_subscription: dict | None
    next_booking: dict | None
    bookings_count: int
    today_challenge: dict | None
    last_measurement: dict | None
    recommendations: list[str]
