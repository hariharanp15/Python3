from pydantic import BaseModel

class PatientCreate(BaseModel):
    name: str
    phone: str

class PatientOut(PatientCreate):
    id: int

    class Config:
        orm_mode = True