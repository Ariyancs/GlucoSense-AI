from backend.app.database.mongodb import prediction_collection


class AnalyticsService:

    @staticmethod
    def get_analytics():

        docs = list(prediction_collection.find())

        total = len(docs)

        if total == 0:
            return {
                "total_predictions": 0,
                "average_glucose": 0,
                "highest_glucose": 0,
                "lowest_glucose": 0,
                "latest_predictions": []
            }

        glucose_values = [
            d["prediction"]["Estimated_Glucose"]
            for d in docs
        ]

        latest = []

        for doc in sorted(
            docs,
            key=lambda x: x["created_at"],
            reverse=True
        )[:5]:

            latest.append({
                "id": str(doc["_id"]),
                "glucose": doc["prediction"]["Estimated_Glucose"],
                "created_at": doc["created_at"]
            })

        return {

            "total_predictions": total,

            "average_glucose": round(
                sum(glucose_values) / total,
                2
            ),

            "highest_glucose": max(glucose_values),

            "lowest_glucose": min(glucose_values),

            "latest_predictions": latest

        }