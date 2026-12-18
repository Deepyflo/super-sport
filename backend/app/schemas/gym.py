from app.schemas.user import ORMModel


class GymRead(ORMModel):
    id: int
    name: str
    slug: str
    description: str
    address: str
    city: str
    postal_code: str
    latitude: float
    longitude: float
    opening_hours: dict
    equipment: list
    capacity: int
    image_url: str
    phone: str
