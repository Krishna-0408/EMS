from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import User

from app.dependencies.auth import get_current_user

from app.schemas.auth_schema import (
    ProfileResponse,
    UpdateProfile
)

from app.services.profile_service import (
    get_profile,
    update_profile
)

from app.services.profile_service import change_password
from app.schemas.auth_schema import ChangePassword

router = APIRouter(
    prefix="/profile",
    tags=["Profile"]
)


@router.get(
    "/",
    response_model=ProfileResponse
)
def profile(
    current_user: User = Depends(get_current_user)
):

    return get_profile(current_user)


@router.put(
    "/",
    response_model=ProfileResponse
)
def edit_profile(
    profile: UpdateProfile,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return update_profile(
        current_user,
        profile,
        db
    )

@router.put("/change-password")
def change_password_api(
    request: ChangePassword,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return change_password(
        current_user,
        request,
        db
    )