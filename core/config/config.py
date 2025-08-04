import os
import dotenv

dotenv.load_dotenv()

class Config:
    APP_HOST: str
    APP_PORT: int

    API_URL: str
    TOKEN: str
    DEAL_ID: int
    FIELD_ID: int

    def __init__(self):
        self.APP_HOST = os.getenv("APP_HOST")
        self.APP_PORT = os.getenv("APP_PORT")
        self.API_URL = os.getenv("API_URL")
        self.TOKEN = os.getenv("TOKEN")
        self.DEAL_ID = os.getenv("DEAL_ID")
        self.FIELD_ID = os.getenv("FIELD_ID")


def new() -> Config:
    return Config()