from pymongo import MongoClient, ASCENDING, DESCENDING
from app.config import settings

client = MongoClient(settings.mongodb_uri, serverSelectionTimeoutMS=5000)
db = client[settings.mongodb_db]
users_collection = db["users"]
entries_collection = db["entries"]

def create_indexes():
    users_collection.create_index([("email", ASCENDING)], unique=True)
    entries_collection.create_index([
        ("user_id", ASCENDING),
        ("created_at", DESCENDING)
    ])
