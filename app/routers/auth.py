from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.auth_schema import UserSignup
from app.services.auth_service import signup_user
from app.schemas.auth_schema import UserLogin
from app.services.auth_service import login_user
from fastapi.security import OAuth2PasswordBearer
from app.services.auth_service import logout_user

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/signup",
    status_code=status.HTTP_201_CREATED
)
def signup(
    user: UserSignup,
    db: Session = Depends(get_db)
):
    result = signup_user(user, db)

    if not result["status"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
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