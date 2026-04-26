from pymongo import MongoClient
from app.config import MONGO_URI

client = MongoClient(MONGO_URI)
db = client.iot
collection = db.metrics
reports_collection = db.reports