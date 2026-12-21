from util.property_util import PropertyUtil


class MongoConnection:
    client = None

    @staticmethod
    def get_database():
        from pymongo import MongoClient
        config = PropertyUtil.get_settings()["mongodb"]
        if MongoConnection.client is None:
            client = MongoClient(config["uri"], serverSelectionTimeoutMS=5000)
            try:
                client.admin.command("ping")
            except Exception:
                client.close()
                raise
            MongoConnection.client = client
        return MongoConnection.client[config["database"]]

    @staticmethod
    def close_connection():
        if MongoConnection.client is not None:
            MongoConnection.client.close()
            MongoConnection.client = None
