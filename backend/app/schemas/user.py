from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.models.user import UserRole


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class LoginRequest(BaseModel):
    username: str = Field(min_length=2, max_length=50)
    password: str = Field(min_length=2, max_length=128)


class RegisterRequest(BaseModel):
    username: str = Field(min_length=3, max_length=50, pattern=r"^[a-zA-Z0-9_.-]+$")
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)
    first_name: str = Field(default="", max_length=80)
    last_name: str = Field(default="", max_length=80)


class UserUpdate(BaseModel):
    email: EmailStr | None = None
    first_name: str | None = Field(default=None, max_length=80)
    last_name: str | None = Field(default=None, max_length=80)
    phone: str | None = Field(default=None, max_length=30)
    birth_date: date | None = None
    height_cm: float | None = Field(default=None, gt=50, lt=260)
    fitness_goal: str | None = Field(default=None, max_length=255)
    avatar_url: str | None = Field(default=None, max_length=255)


class AdminUserCreate(RegisterRequest):
    role: UserRole = UserRole.MEMBER
    is_active: bool = True


class AdminUserUpdate(UserUpdate):
    role: UserRole | None = None
    is_active: bool | None = None


class ChangePasswordRequest(BaseModel):
    current_password: str = Field(min_length=2, max_length=128)
    new_password: str = Field(min_length=6, max_length=128)


class UserRead(ORMModel):
    id: int
    username: str
    email: str
    first_name: str
    last_name: str
    role: UserRole
    is_active: bool
    phone: str | None = None
    birth_date: date | None = None
    height_cm: float | None = None
    fitness_goal: str | None = None
    avatar_url: str | None = None
    xp: int
    level: int
    created_at: datetime


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserRead
