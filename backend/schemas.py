from pydantic import BaseModel  # type: ignore[import]

class PatientData(BaseModel):

    Pregnancies: int
    BloodPressure: float
    SkinThickness: float
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int
    Outcome: int