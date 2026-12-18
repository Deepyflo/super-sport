from pydantic import Field

from app.schemas.user import ORMModel


class GymCreate(ORMModel):
    name: str = Field(min_length=2, max_length=120)
    description: str = Field(default="", max_length=5000)
    address: str = Field(min_length=2, max_length=255)
    city: str = Field(min_length=2, max_length=120)
    postal_code: str = Field(default="", max_length=20)
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    opening_hours: dict[str, str] = Field(default_factory=dict)
    equipment: list[str] = Field(default_factory=list)
    capacity: int = Field(default=100, gt=0)
    image_url: str = Field(default="", max_length=255)
    phone: str = Field(default="", max_length=30)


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
