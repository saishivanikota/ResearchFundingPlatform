from sqlalchemy import text

from app.core.config import settings
from app.database.database import engine

print("HOST :", settings.DATABASE_HOST)
print("PORT :", settings.DATABASE_PORT)
print("NAME :", settings.DATABASE_NAME)
print("USER :", settings.DATABASE_USER)

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print("✅ Successfully connected!")
        print(result.fetchone()[0])

except Exception as e:
    print("❌ Connection failed!")
    print(e)
