from pydantic import BaseModel, EmailStr, Field
from typing import Optional


# -----------------------------
# Signup Request
# -----------------------------
class UserSignup(BaseModel):

    full_name: str = Field(..., min_length=3, max_length=100)

    email: EmailStr

    password: str = Field(..., min_length=6)

    role: Optional[str] = "User"


# -----------------------------
# Login Request
# -----------------------------
class UserLogin(BaseModel):

    email: EmailStr

    password: str


# -----------------------------
# Token Response
# -----------------------------
class Token(BaseModel):

    access_token: str

    token_type: str


# -----------------------------
# Forgot Password
# -----------------------------
class ForgotPassword(BaseModel):

    email: EmailStr


# -----------------------------
# Verify OTP
# -----------------------------
class VerifyOTP(BaseModel):
    email: EmailStr
    otp: str = Field(..., min_length=6, max_length=6)


# -----------------------------
# Reset Password
# -----------------------------
class ResetPassword(BaseModel):
    email: EmailStr
    new_password: str = Field(..., min_length=6, max_length=100)
    confirm_password: str = Field(..., min_length=6, max_length=100)

# -----------------------------
# Login Response
# -----------------------------
class TokenResponse(BaseModel):

    access_token: str

    token_type: str = "Bearer"

    role: str

    full_name: str

# -----------------------------
# Profile Response
# -----------------------------
class ProfileResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: str
    is_active: bool

    class Config:
        from_attributes = True


# -----------------------------
# Update Profile
# -----------------------------
class UpdateProfile(BaseModel):
    full_name: str | None = None

from pydantic import BaseModel, Field

class ChangePassword(BaseModel):
    current_password: str = Field(..., min_length=6)
    new_password: str = Field(..., min_length=6)
    confirm_password: str = Field(..., min_length=6)