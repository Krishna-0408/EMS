from sqlalchemy.orm import Session

from app.database.models import User
from app.schemas.auth_schema import UserSignup
from app.utils.password import hash_password
from app.utils.password import verify_password
from app.core.security import create_access_token
from app.database.models import BlacklistedToken
from fastapi import BackgroundTasks
from app.core.email import send_welcome_email

def signup_user(user: UserSignup, db: Session, background_tasks: BackgroundTasks):

    # Check if email already exists
    existing_user = (
        db.query(User)
        .filter(User.email == user.email)
        .first()
    )

    if existing_user:
        return {
            "status": False,
            "message": "Email already registered."
        }

    # Hash password
    hashed_password = hash_password(user.password)

    # Create new user
    new_user = User(
        full_name=user.full_name,
        email=user.email,
        password=hashed_password,
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    background_tasks.add_task(
        send_welcome_email,
        new_user.email,
        new_user.full_name
)

    return {
        "status": True,
        "message": "User registered successfully.",
        "data": {
            "id": new_user.id,
            "full_name": new_user.full_name,
            "email": new_user.email,
            "role": new_user.role
        }
    }

def login_user(user, db: Session):

    # Find user by email
    db_user = (
        db.query(User)
        .filter(User.email == user.email)
        .first()
    )

    if not db_user:
        return {
            "status": False,
            "message": "Invalid email or password."
        }

    # Verify password
    if not verify_password(user.password, db_user.password):
        return {
            "status": False,
            "message": "Invalid email or password."
        }

    # Create JWT Token
    access_token = create_access_token(
        {
            "sub": db_user.email,
            "role": db_user.role
        }
    )

    return {
        "status": True,
        "message": "Login successful.",
        "access_token": access_token,
        "token_type": "Bearer",
        "role": db_user.role,
        "full_name": db_user.full_name
    }
def logout_user(
    token: str,
    db: Session
):

    blacklisted = BlacklistedToken(
        token=token
    )

    db.add(blacklisted)

    db.commit()

    return {
        "message": "Logged out successfully."
    }