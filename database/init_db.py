from db_config import engine
# pyrefly: ignore [missing-import]
from models import Base

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")