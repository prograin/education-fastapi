from sqlalchemy import create_engine
from app.core.config import setting

engine = create_engine(setting.database_url)
