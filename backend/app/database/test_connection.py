from app.database.database import (
    engine,
    DATABASE_HOST,
    DATABASE_PORT,
    DATABASE_NAME,
    DATABASE_USER,
)

from sqlalchemy import text

print("HOST :", DATABASE_HOST)
print("PORT :", DATABASE_PORT)
print("NAME :", DATABASE_NAME)
print("USER :", DATABASE_USER)

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print("✅ Successfully connected!")
        print(result.fetchone()[0])

except Exception as e:
    print("❌ Connection failed!")
    print(e)