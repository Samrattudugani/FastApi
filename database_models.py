from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class ProductDB(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    description = Column(String)
    price = Column(Float)
    quantity = Column(Integer)



# from sqlalchemy.ext.declarative import declarative_base
# from sqlalchemy.ext.declarative import Column, Integer,String, Float


# Base = declarative_base()
# class Product(Base):
#     __tablename__ = "product"
#     id = Column(Integer, primary_key= True, ndex = True)
#     name: Column(String)
#     description: Column(String)
#     price: Column(float)
#     quantity: Column(Integer)


