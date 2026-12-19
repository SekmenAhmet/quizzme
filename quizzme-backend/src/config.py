import os

from dotenv import load_dotenv

load_dotenv()

config = {
    "PORT": int(os.environ.get("PORT", "8000")),
    "DB_PATH": os.environ.get("DB_PATH", "quizzme.db"),
    "ADMIN_PASSWORD": os.environ.get("ADMIN_PASSWORD", "iloveflask"),
    "SECRET_KEY": os.environ.get("SECRET_KEY", "change-me"),
    "TOKEN_TTL": int(os.environ.get("TOKEN_TTL", "3600")),
    "CORS_ORIGIN": os.environ.get("CORS_ORIGIN", "http://localhost:3000"),
}
