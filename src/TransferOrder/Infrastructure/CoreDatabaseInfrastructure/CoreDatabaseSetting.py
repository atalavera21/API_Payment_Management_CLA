import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
from Core.Application.Helpers.EncryptDecryptCredentials import EncryptDecryptCredentials

load_dotenv()

class CoreDatabaseSetting:    
    _instance = None
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            credential_encryptor = EncryptDecryptCredentials()
            cls._instance = super().__new__(cls, *args, **kwargs)
            if os.getenv('APP_ENV') == 'dev':
                connection_path = "mongodb://10.5.81.16:27017/?directConnection=true&serverSelectionTimeoutMS=2000"
            else:
                mongo_user = credential_encryptor.desencriptar(os.getenv('MONGO_DB_USER'))
                mongo_password = credential_encryptor.desencriptar(os.getenv('MONGO_DB_PASSWORD'))
                connection_path = f"{os.getenv('MONGO_DB_TYPE')}://{mongo_user}:{mongo_password}@{os.getenv('MONGO_DB_SERVER')}"
            cls._instance.client = AsyncIOMotorClient(f"{connection_path}")
            cls._instance.db_name = f"{os.getenv('MONGO_DB_TRANSFER')}"
        return cls._instance

    @classmethod
    def get_instance(cls):        
        instance = cls()
        db = instance.client[instance.db_name]
        return db