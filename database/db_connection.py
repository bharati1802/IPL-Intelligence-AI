
import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL
from sqlalchemy.engine import make_url

# Load environment variables from the project root.
project_root = Path(__file__).resolve().parent.parent
local_env_file = project_root / ".env.local"
env_file = project_root / ".env"
if local_env_file.exists():
    load_dotenv(local_env_file, override=False)
if env_file.exists():
    load_dotenv(env_file, override=False)

DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL:
    DATABASE_URL = make_url(DATABASE_URL)

    if DATABASE_URL.drivername in {"postgres", "postgresql"}:
        DATABASE_URL = DATABASE_URL.set(drivername="postgresql+psycopg")
    elif DATABASE_URL.drivername != "postgresql+psycopg":
        raise ValueError(
            "DATABASE_URL must use the PostgreSQL psycopg driver."
        )

    sslmode = DATABASE_URL.query.get("sslmode")
    if sslmode is None:
        DATABASE_URL = DATABASE_URL.update_query_dict(
            {"sslmode": "require"}
        )
    elif sslmode.lower() not in {"require", "verify-ca", "verify-full"}:
        raise ValueError(
            "DATABASE_URL must use an SSL mode that requires TLS."
        )
else:
    # Keep the existing component-based configuration for local PostgreSQL.
    DB_HOST = os.getenv("DB_HOST")
    DB_PORT = os.getenv("DB_PORT")
    DB_NAME = os.getenv("DB_NAME")
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")

    required_settings = {
        "DB_HOST": DB_HOST,
        "DB_PORT": DB_PORT,
        "DB_NAME": DB_NAME,
        "DB_USER": DB_USER,
        "DB_PASSWORD": DB_PASSWORD
    }

    missing_settings = [
        key for key, value in required_settings.items() if not value
    ]

    if missing_settings:
        raise ValueError(
            f"Missing database settings: {', '.join(missing_settings)}"
        )

    query = {}
    sslmode = os.getenv("DB_SSLMODE")
    if sslmode:
        query["sslmode"] = sslmode

    DATABASE_URL = URL.create(
        drivername="postgresql+psycopg",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=int(DB_PORT),
        database=DB_NAME,
        query=query
    )

# Create SQLAlchemy engine
engine = create_engine(DATABASE_URL)

# Test database connection
with engine.connect() as connection:
    result = connection.execute(text("SELECT version();"))
    print("PostgreSQL connected successfully!")
    print(result.fetchone()[0])
