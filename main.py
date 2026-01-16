from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Patient
from schemas import PatientCreate, PatientUpdate


DATABASE_URL = "sqlite:///./patients.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return "APIS WORKing properlY"


@app.get("/patients/")
def get_patients():
    session = SessionLocal()
    patients = session.query(Patient).all()
    session.close()
    return patients


@app.get("/patients/{patient_id}")
def get_patient(patient_id: int):
    session = SessionLocal()
    patient = session.query(Patient).filter(Patient.id == patient_id).first()
    session.close()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


@app.post("/create/")
def create_patient(patient: PatientCreate):
    session = SessionLocal()
    new_patient = Patient(name=patient.name, age=patient.age)
    session.add(new_patient)
    session.commit()
    session.refresh(new_patient)
    session.close()
    return new_patient


@app.put("/update/{patient_id}")
def update_patient(patient_id: int, patient_update: PatientUpdate):
    session = SessionLocal()
    patient = session.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        session.close()
        raise HTTPException(status_code=404, detail="Patient not found")
    
    if patient_update.name is not None:
        patient.name = patient_update.name
    if patient_update.age is not None:
        patient.age = patient_update.age

    session.commit()
    session.refresh(patient)
    session.close()
    return patient


@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: int):
    session = SessionLocal()
    patient = session.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        session.close()
        raise HTTPException(status_code=404, detail="Patient not found")
    
    session.delete(patient)
    session.commit()
    session.close()
    return {"detail": "Patient deleted successfully"}
