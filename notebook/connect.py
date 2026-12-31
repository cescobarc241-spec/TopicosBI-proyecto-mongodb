import os
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import PyMongoError

load_dotenv()


def _resolve_uri() -> tuple[str, str]:
    target = os.getenv("MONGO_TARGET", "local").strip().lower()
    atlas_uri = os.getenv("MONGODB_URI_ATLAS", "").strip()
    local_uri = (
        os.getenv("MONGODB_URI", "").strip()
        or os.getenv("MONGO_URI", "").strip()
        or "mongodb://localhost:27017"
    )

    if target == "atlas" and atlas_uri and "<usuario>" not in atlas_uri:
        return atlas_uri, "MongoDB Atlas"
    return local_uri, "MongoDB Localhost"


MONGO_URI, TARGET_LABEL = _resolve_uri()
DB_NAME = (
    os.getenv("MONGODB_NAME", "").strip()
    or os.getenv("MONGO_DB", "").strip()
    or "biblioteca27"
)

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
db = client[DB_NAME]


def test_connection() -> bool:
    try:
        client.admin.command("ping")
        return True
    except PyMongoError as exc:
        print(f"Error de conexión a {TARGET_LABEL}: {exc}")
        return False


if __name__ == "__main__":
    if test_connection():
        print(f"Conectado a {TARGET_LABEL} | DB: {DB_NAME}")
        print("Colecciones existentes:", db.list_collection_names())