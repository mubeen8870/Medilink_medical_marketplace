from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MONGO_URL: str = "mongodb://localhost:27017"  # your MongoDB URI
    DB_NAME: str = "medilink_db"                 # your database name

settings = Settings()
