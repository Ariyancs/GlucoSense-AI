from sqlalchemy import Column
from sqlalchemy import Float
from sqlalchemy import Integer
from sqlalchemy import String

from backend.app.database.database import Base


class PredictionHistory(Base):

    __tablename__ = "prediction_history"

    id = Column(Integer, primary_key=True, index=True)

    pregnancies = Column(Integer)

    blood_pressure = Column(Float)

    skin_thickness = Column(Float)

    insulin = Column(Float)

    bmi = Column(Float)

    diabetes_pedigree_function = Column(Float)

    age = Column(Integer)

    outcome = Column(Integer)

    predicted_glucose = Column(Float)

    created_at = Column(String)