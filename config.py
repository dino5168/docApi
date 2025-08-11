from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    secret_key: str
    debug: bool = False
    document_root: str = "D:/UNITEK_DOC"
    upload_dir: str = "D:/UNITEK_DOC"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
