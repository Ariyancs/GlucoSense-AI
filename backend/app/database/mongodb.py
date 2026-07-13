from pymongo import MongoClient
from backend.app.core.config import (
    MONGODB_URI,
    DATABASE_NAME,
    COLLECTION_NAME,
)
from backend.app.core.logger import logger

client = MongoClient(MONGODB_URI)

db = client[DATABASE_NAME]

prediction_collection = db[COLLECTION_NAME]

logger.info("MongoDB connected successfully.")