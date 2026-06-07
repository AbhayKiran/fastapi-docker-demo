from fastapi import Depends,FastAPI
from fastapi.middleware.cors import CORSMiddleware
from model import Products
from database import session, engine
import database_model as database_model
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_methods = ["*"],
    allow_headers=["*"]
)

@app.on_event("startup")
def startup():
    database_model.Base.metadata.create_all(bind=engine)
    init_db()

products = [
    Products(id=1 ,name = "iphone" ,description = "iphone magic" ,price = 100000 ,quantity = 1),
    Products(id=2 ,name = "iphone" ,description = "iphone magic" ,price = 100000 ,quantity = 1),
    Products(id=3 ,name = "iphone" ,description = "iphone magic" ,price = 100000 ,quantity = 1),
    Products(id=4 ,name = "iphone" ,description = "iphone magic" ,price = 100000 ,quantity = 1),
    Products(id=5 ,name = "iphone" ,description = "iphone magic" ,price = 100000 ,quantity = 1),
    Products(id=6 ,name = "iphone" ,description = "iphone magic" ,price = 100000 ,quantity = 1)
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()
        
def init_db():
    db = session()
    count = db.query(database_model.Products).count()
    
    if count == 0:
        for product in products:
            db.add(database_model.Products(**product.model_dump()))
        db.commit()

@app.get("/")
def greet():
    return "Welcome abhay"


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    return db.query(database_model.Products).all()
    

@app.get("/product/{id}")
def get_products_by_id(id : int,db: Session = Depends(get_db)):
    item =db.query(database_model.Products).filter(database_model.Products.id == id).first()
    if item:
        return item
    return "product not found"
        
@app.post("/product")
def add_product(product : Products,db: Session = Depends(get_db)):
    db.add(database_model.Products(**product.model_dump()))
    db.commit()
    item = db.query(database_model.Products).filter(database_model.Products.id == product.id).first()
    if item:
        return item
    return "product failed to add"

@app.put("/product/{id}")
def update_product(id : int , product : Products):
    for i in range(len(products)):
        if i == id-1:
            products[i] = product
            return products
    return "Product not found"

@app.delete("/product/{id}")
def delete_product(id : int,db : Session = Depends(get_db)):
    done = db.query(database_model.Products).filter(database_model.Products.id == id).delete()
    db.commit()
    if done:
        return "product deleted successfully"
    return "failed to delete product"