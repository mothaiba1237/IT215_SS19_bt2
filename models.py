from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Clinic(Base):
    __tablename__ = "clinics"

    id = Column(Integer, primary_key=True, index=True)
    clinic_name = Column(String(255), nullable=False)
    specialty = Column(String(255), nullable=False)

    # Quan hệ 1-N: Một Clinic có nhiều Doctor
    doctors = relationship(
        "Doctor",
        back_populates="clinic"
    )


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    doctor_code = Column(String(100), unique=True, nullable=False)
    salary = Column(Float, nullable=False)

    clinic_id = Column(
        Integer,
        ForeignKey("clinics.id"),
        nullable=False
    )

    # N-1: Doctor thuộc một Clinic
    clinic = relationship(
        "Clinic",
        back_populates="doctors"
    )

    # Quan hệ 1-1: Doctor có duy nhất một License
    license = relationship(
        "License",
        back_populates="doctor",
        uselist=False
    )


class License(Base):
    __tablename__ = "licenses"

    id = Column(Integer, primary_key=True, index=True)

    license_number = Column(
        String(100),
        unique=True,
        nullable=False
    )

    issue_by = Column(
        String(255),
        nullable=False
    )

    doctor_id = Column(
        Integer,
        ForeignKey("doctors.id"),
        unique=True,
        nullable=False
    )

    # 1-1: License thuộc về một Doctor
    doctor = relationship(
        "Doctor",
        back_populates="license"
    )