from pydantic_settings import BaseSettings
class Settings(BaseSettings):
  openai_api_key: str=""
  backend_port: int=8000
  sqlite_url: str="sqlite:///./wen_tan.db"
  chroma_persist_dir: str="./chroma_db"
  upload_dir: str="./uploads"

  class Config:
    env_file = ".env"