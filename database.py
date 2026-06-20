from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:samrat14@localhost:5432/fastapi_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)




# from sqlalchemy.orm import sessionmaker
# from sqlalchemy import create_engine
# db_url = "postgresql://postgres:samrat14@localhost:5432/fastapi_db"
# engine = create_engine(db_url)
# session = sessionmaker(autocommit = False, autoflush =False, bind= engine)