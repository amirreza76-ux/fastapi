from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from .config import setting
from urllib.parse import quote_plus

password = quote_plus(setting.database_password)
 
SQLALCHEMY_DATABASE_URL=f'postgresql+psycopg://{setting.database_username}:' \
f'{password}@{setting.database_hostname}:{setting.database_port}/{setting.database_name}'


engine=create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal=sessionmaker(autoflush=False,autocommit=False,bind=engine)

Base=declarative_base( )

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


    