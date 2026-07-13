from backend.app.database.mongodb import prediction_collection


class HistoryService:

    @staticmethod
    def get_all_predictions():

        documents = []

        for doc in prediction_collection.find().sort("created_at", -1):

            doc["_id"] = str(doc["_id"])

            documents.append(doc)

        return documents