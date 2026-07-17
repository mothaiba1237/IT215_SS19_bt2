from fastapi import HTTPException
from sqlalchemy.orm import Session

from app import models, schemas


def create_clinic(
    db: Session,
    clinic: schemas.ClinicCreate
):
    try:
        new_clinic = models.Clinic(
            **clinic.model_dump()
        )

        db.add(new_clinic)
        db.commit()
        db.refresh(new_clinic)

        return new_clinic

    except Exception:
        db.rollback()
        raise


def get_clinic(
    db: Session,
    clinic_id: int
):
    clinic = (
        db.query(models.Clinic)
        .filter(models.Clinic.id == clinic_id)
        .first()
    )

    if clinic is None:
        raise HTTPException(
            status_code=404,
            detail="Clinic not found"
        )

    return clinic


def update_doctor(
    db: Session,
    doctor_id: int,
    doctor_update: schemas.DoctorUpdate
):
    doctor = (
        db.query(models.Doctor)
        .filter(models.Doctor.id == doctor_id)
        .first()
    )

    if doctor is None:
        raise HTTPException(
            status_code=404,
            detail="Doctor not found"
        )

    try:
        update_data = doctor_update.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(
                doctor,
                key,
                value
            )

        db.commit()
        db.refresh(doctor)

        return doctor

    except Exception:
        db.rollback()
        raise


def delete_license(
    db: Session,
    license_id: int
):
    license = (
        db.query(models.License)
        .filter(models.License.id == license_id)
        .first()
    )

    if license is None:
        raise HTTPException(
            status_code=404,
            detail="License not found"
        )

    try:
        db.delete(license)
        db.commit()

        return {
            "message": "License deleted successfully"
        }

    except Exception:
        db.rollback()
        raise