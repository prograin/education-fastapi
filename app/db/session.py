from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import setting


engine = create_engine(setting.database_url)

sessionLocal = sessionmaker(bind=engine, autocommit=False)


def get_db() -> Generator:
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()
