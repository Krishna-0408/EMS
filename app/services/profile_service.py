from sqlalchemy.orm import Session

from app.database.models import User
from app.schemas.auth_schema import UpdateProfile
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.database.models import User
from app.schemas.auth_schema import ChangePassword
from app.utils.password import (
    verify_password,
    hash_password
)


def get_profile(current_user: User):

    return current_user


def update_profile(
    current_user: User,
    profile: UpdateProfile,
    db: Session
):

    update_data = profile.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(current_user, key, value)

    db.commit()
    db.refresh(current_user)

    return current_user

def change_password(
    current_user: User,
    request: ChangePassword,
    db: Session
):

    # Verify current password
    if not verify_password(
        request.current_password,
        current_user.password
    ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Current password is incorrect."
        )

    # Check new password and confirm password
    if request.new_password != request.confirm_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="New password and confirm password do not match."
        )

    # Prevent using the same password
    if verify_password(
        request.new_password,
        current_user.password
    ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="New password cannot be the same as the current password."
        )

    # Update password
    current_user.password = hash_password(
        request.new_password
    )

    db.commit()

    return {
        "message": "Password changed successfully."
    }