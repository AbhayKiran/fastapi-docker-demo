
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "postgresql://postgres:password@db:5432/productsdb"
engine = create_engine(db_url)
session = sessionmaker(autoflush= False , autocommit = False , bind=engine)