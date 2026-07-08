from pathlib import Path
from urllib.parse import quote_plus

from dotenv import dotenv_values
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Path to backend/.env
BASE_DIR = Path(__file__).resolve().parents[2]
ENV_FILE = BASE_DIR / ".env"

# Read .env
config = dotenv_values(ENV_FILE)

DATABASE_HOST = config["DATABASE_HOST"]
DATABASE_PORT = config["DATABASE_PORT"]
DATABASE_NAME = config["DATABASE_NAME"]
DATABASE_USER = config["DATABASE_USER"]

# Encode special characters in password
DATABASE_PASSWORD = quote_plus(config["DATABASE_PASSWORD"])

DATABASE_URL = (
    f"postgresql://{DATABASE_USER}:{DATABASE_PASSWORD}"
    f"@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()