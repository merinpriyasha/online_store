import os
from pathlib import Path
from dotenv import load_dotenv

# Find the .env file in the project root
env_path = Path(__file__).resolve().parent.parent / ".env"

# Load environment variables
load_dotenv(env_path)

def get_required_env(environment):
    value = os.getenv(environment)

    if value is None:
        raise ValueError(f"{environment} environment variable is required")

    return value

class Settings:
    def __init__(self):
        self.DB_NAME = get_required_env("DB_NAME")
        self.DB_HOST = get_required_env("DB_HOST")
        self.DB_PORT = get_required_env("DB_PORT")
        self.DB_USERNAME = get_required_env("DB_USERNAME")
        self.DB_PASSWORD = get_required_env("DB_PASSWORD")


# Create one settings object
settings = Settings()
