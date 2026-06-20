from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal, engine
from database_models import Base, ProductDB
from models import Product

app = FastAPI()

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


sample_products = [
    Product(id=1, name="phn", description="budget phn", price=2999, quantity=10),
    Product(id=2, name="Dell Inspiron 15", description="15.6-inch laptop with Intel i5 processor", price=54999, quantity=10),
    Product(id=3, name="HP Pavilion 14", description="Lightweight laptop with 8GB RAM", price=62999, quantity=8),
    Product(id=4, name="Lenovo IdeaPad Slim 3", description="Budget laptop for students", price=42999, quantity=15),
    Product(id=5, name="Boat Rockerz 450", description="Wireless Bluetooth headphones", price=1499, quantity=25),
    Product(id=6, name="Seagate 1TB External HDD", description="Portable external hard drive", price=4499, quantity=14)
]


def init_db():
    db = SessionLocal()

    try:
        for product in sample_products:
            existing_product = db.query(ProductDB).filter(ProductDB.id == product.id).first()

            if existing_product is None:
                db_product = ProductDB(
                    id=product.id,
                    name=product.name,
                    description=product.description,
                    price=product.price,
                    quantity=product.quantity
                )
                db.add(db_product)

        db.commit()

    finally:
        db.close()


init_db()


@app.get("/")
def greet():
    return {"message": "WELCOME TO MY WEBSITE"}


@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db_product = ProductDB(
        id=product.id,
        name=product.name,
        description=product.description,
        price=product.price,
        quantity=product.quantity
    )

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    products = db.query(ProductDB).all()
    return products


@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    product = db.query(ProductDB).filter(ProductDB.id == id).first()
    
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


@app.put("/products/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(ProductDB).filter(ProductDB.id == id).first()

    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    db_product.name = product.name
    db_product.description = product.description
    db_product.price = product.price
    db_product.quantity = product.quantity

    db.commit()
    db.refresh(db_product)

    return {"message": "Product updated successfully", "product": db_product}


@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(ProductDB).filter(ProductDB.id == id).first()

    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(db_product)
    db.commit()

    return {"message": "Product deleted successfully"}


# from fastapi import FastAPI
# from models import Product
# from database import session , engine
# import database_models
# app = FastAPI()
# database_models.Base.metadata.create_all(bind = engine)
# @app.get("/")
# def greet():
#     return "WELCOME TO MY WEBSITE"

# products = [
#     Product(id=1, name="phn", description="budget phn", price=2999, quantity=10),
#     Product(id=2, name="Dell Inspiron 15", description="15.6-inch laptop with Intel i5 processor", price=54999, quantity=10),
#     Product(id=3, name="HP Pavilion 14", description="Lightweight laptop with 8GB RAM", price=62999, quantity=8),
#     Product(id=4, name="Lenovo IdeaPad Slim 3", description="Budget laptop for students", price=42999, quantity=15),
#     Product(id=5, name="Boat Rockerz 450", description="Wireless Bluetooth headphones", price=1499, quantity=25),
#     Product(id=6, name="Seagate 1TB External HDD", description="Portable external hard drive", price=4499, quantity=14)
# ]

# @app.get("/products")
# def get_all_products():
#     # db Connection
#     db = session()
#     db.query()
#     return products
# @app.get("/product/{id}")
# def get_product_by_id(id: int):
#     for p in products:
#         if p.id == id:
#             return p
#         else:
#             return "NO PRODUCT"
#     return products(id-1) 
# @app.post("/product")
# def add_product(product: Product):
#     products.append(product)
#     return product

# @app.put("/product")
# def update_product(id: int , product: Product):
#     for i in range(len(products)):
#         if products[i].id == id:
#             products[i] = product
#             return "PRODUCT ADDED SUCSESSFULLY"
        
#     return "NO PRODUCT FOUND"         

# @app.delete("/product")
# def delete_product(id: int):
#     for i in range(len(products)):
#         if products[i].id == id:
#             del products[i] 
#             return "PRODUCT DELETED"
#     return "NOT FOUND"




# # cd D:\FastApi 
# # # conda activate fastapi_env 
# # # python -m uvicorn mainprac:app --reload