from pydantic import BaseModel

class PatientCreate(BaseModel):
    name: str
    age: int

class PatientUpdate(BaseModel):
    name: str | None = None
    age: int | None = None