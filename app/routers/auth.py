from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.auth_schema import UserSignup
from app.services.auth_service import signup_user
from app.schemas.auth_schema import UserLogin
from app.services.auth_service import login_user
from fastapi.security import OAuth2PasswordBearer
from app.services.auth_service import logout_user
from fastapi import BackgroundTasks
from app.schemas.auth_schema import ForgotPassword
from app.services.password_service import forgot_password
from app.schemas.auth_schema import ResetPassword
from app.services.password_service import reset_password
from app.schemas.auth_schema import VerifyOTP
from app.services.password_service import verify_otp


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/signup")
def signup(
    user: UserSignup,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):

    result = signup_user(
        user,
        db,
        background_tasks
    )

    if not result["status"]:
        raise HTTPException(
            status_code=400,
            detail=result["message"]
        )

    return result

@router.post("/login")
def login(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    result = login_user(user, db)

    if not result["status"]:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=result["message"]
        )

    return result


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)

@router.post("/logout")
def logout(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):

    return logout_user(
        token,
        db
    )

@router.post("/forgot-password")
def forgot_password_api(
    request: ForgotPassword,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):

    result = forgot_password(
        request,
        db,
        background_tasks
    )

    if not result["status"]:
        raise HTTPException(
            status_code=404,
            detail=result["message"]
        )

    return result

@router.post("/verify-otp")
def verify_otp_api(
    request: VerifyOTP,
    db: Session = Depends(get_db)
):
    return verify_otp(
        request,
        db
    )


@router.post("/reset-password")
def reset_password_api(
    request: ResetPassword,
    db: Session = Depends(get_db)
):
    return reset_password(request, db)