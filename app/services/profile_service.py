from sqlalchemy.orm import Session

from app.database.models import User
from app.schemas.auth_schema import UpdateProfile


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