from datetime import datetime, timedelta

from fastapi import BackgroundTasks
from sqlalchemy.orm import Session

from app.core.email import send_otp_email
from app.core.otp import generate_otp
from app.database.models import User, OTP
from app.schemas.auth_schema import ForgotPassword
from app.schemas.auth_schema import ResetPassword,VerifyOTP
from app.utils.password import hash_password

def forgot_password(
    request: ForgotPassword,
    db: Session,
    background_tasks: BackgroundTasks
):

    # Check user exists
    user = (
        db.query(User)
        .filter(User.email == request.email)
        .first()
    )

    if not user:
        return {
            "status": False,
            "message": "User not found."
        }

    # Delete previous OTP
    db.query(OTP).filter(
        OTP.email == request.email
    ).delete()

    # Generate OTP
    otp = generate_otp()

    expiry = datetime.utcnow() + timedelta(minutes=10)

    otp_record = OTP(
        email=request.email,
        otp=otp,
        expiry_time=expiry,
        is_verified=False
    )

    db.add(otp_record)

    db.commit()

    # Send OTP email
    background_tasks.add_task(
        send_otp_email,
        request.email,
        otp
    )

    return {
        "status": True,
        "message": "OTP sent successfully."
    }

def reset_password(request: ResetPassword, db: Session):

    # Check password match
    if request.new_password != request.confirm_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="New password and confirm password do not match."
        )

    # Check verified OTP
    otp_record = (
        db.query(OTP)
        .filter(
            OTP.email == request.email,
            OTP.is_verified == True
        )
        .first()
    )

    if not otp_record:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="OTP verification required."
        )

    # Find user
    user = (
        db.query(User)
        .filter(User.email == request.email)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found."
        )

    # Update password
    user.password = hash_password(request.new_password)

    db.commit()

    # Delete OTP after successful reset
    db.delete(otp_record)
    db.commit()

    return {
        "message": "Password reset successfully."
    }


def verify_otp(
    request: VerifyOTP,
    db: Session
):

    otp_record = (
        db.query(OTP)
        .filter(
            OTP.email == request.email,
            OTP.otp == request.otp
        )
        .first()
    )

    if not otp_record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Invalid OTP."
        )

    if otp_record.expiry_time < datetime.utcnow():
        db.delete(otp_record)
        db.commit()

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="OTP has expired."
        )

    otp_record.is_verified = True

    db.commit()

    return {
        "message": "OTP verified successfully."
    }