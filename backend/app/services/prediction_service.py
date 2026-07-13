import pandas as pd
from datetime import datetime

from backend.app.ml.model_loader import model
from backend.app.core.logger import logger
from backend.app.database.mongodb import prediction_collection


class PredictionService:

    @staticmethod
    def predict(patient):

        logger.info("Prediction request received.")

        # Convert request to dictionary
        patient_data = patient.model_dump()

        # DataFrame for ML model
        df = pd.DataFrame([patient_data])

        # Predict glucose
        prediction = model.predict(df)

        glucose = round(float(prediction[0]), 2)

        # MongoDB document
        document = {
            "patient": patient_data,
            "prediction": {
                "Estimated_Glucose": glucose,
                "Unit": "mg/dL"
            },
            "created_at": datetime.utcnow()
        }

        # Save to MongoDB
        prediction_collection.insert_one(document)

        logger.info("Prediction saved to MongoDB.")

        return glucose