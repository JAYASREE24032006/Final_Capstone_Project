from datetime import datetime, timezone
from util.mongo_connection import MongoConnection


class ActivityLog:
    def __init__(self, database=None):
        if database is None:
            database = MongoConnection.get_database()
        self.collection = database["activity_log"]

    def log(self, operation, record_id, actor, details):
        self.collection.insert_one({
            "operation": operation,
            "record_id": record_id,
            "actor": actor,
            "timestamp": datetime.now(timezone.utc),
            "details": details
        })

    def find(self, record_id=None, start=None, end=None):
        query = {}
        if record_id is not None:
            query["record_id"] = record_id
        if start is not None or end is not None:
            query["timestamp"] = {}
            if start is not None:
                query["timestamp"]["$gte"] = start
            if end is not None:
                query["timestamp"]["$lt"] = end
        return list(self.collection.find(query, {"_id": 0}).sort("timestamp", -1))

    def counts(self):
        return list(self.collection.aggregate([
            {"$group": {"_id": "$operation", "count": {"$sum": 1}}},
            {"$sort": {"_id": 1}}
        ]))
