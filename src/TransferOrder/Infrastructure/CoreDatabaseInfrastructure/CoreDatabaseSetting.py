import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv()

class CoreDatabaseSetting:    
    _instance = None
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls, *args, **kwargs)
            # cls._instance.client = AsyncIOMotorClient(f"{os.getenv('MONGO_DB_TYPE')}://{os.getenv('MONGO_DB_USER')}:{os.getenv('MONGO_DB_PASSWORD')}@{os.getenv('MONGO_DB_SERVER')}")
            connection_path = "mongodb://10.5.81.16:27017/?directConnection=true&serverSelectionTimeoutMS=2000"
            cls._instance.client = AsyncIOMotorClient(f"{connection_path}")
            cls._instance.db_name = f"{os.getenv('MONGO_DB_TRANSFER')}"
        return cls._instance

    @classmethod
    def get_instance(cls):        
        instance = cls()
        db = instance.client[instance.db_name]
        return db