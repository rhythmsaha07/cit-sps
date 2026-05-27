from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings


class Database:
    """Holds the MongoDB client and database reference."""
    client: AsyncIOMotorClient = None
    db = None


# Single shared database instance
db = Database()


async def connect_to_mongo():
    """
    Called once when the server starts.
    motor.AsyncIOMotorClient creates a connection pool —
    multiple requests can share these connections efficiently.
    """
    print(f"Connecting to MongoDB: {settings.DB_NAME}...")
    db.client = AsyncIOMotorClient(settings.MONGODB_URL)
    db.db = db.client[settings.DB_NAME]
    
    # Test the connection is actually working
    await db.client.admin.command('ping')
    print("MongoDB connection successful!")


async def close_mongo_connection():
    """Called when the server shuts down."""
    if db.client:
        db.client.close()
        print("MongoDB connection closed.")


def get_database():
    """
    Dependency function.
    FastAPI calls this automatically when a route uses Depends(get_database).
    Returns the database object so routes can query collections.
    """
    return db.db