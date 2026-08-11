# pyrefly: ignore [missing-import]
from pydantic_settings import BaseSettings
class Settings(BaseSettings):
    DATABASE_URL:str="mysql+pymysql://root:password@localhost:3306/task_manager_db"
    SECRET_KEY:str = "change-this-to-a-random-secret-key"
    ALGORITHM:str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES:int = 30
    class Config:
        env_file=".env"
settings = Settings()