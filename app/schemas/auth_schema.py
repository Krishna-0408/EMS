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

    otp: str


# -----------------------------
# Reset Password
# -----------------------------
class ResetPassword(BaseModel):

    email: EmailStr

    otp: str

    new_password: str = Field(..., min_length=6)