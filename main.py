from  fastapi import Depends,FastAPI
from models import Product
from database import Session,engine
import database_models
from sqlalchemy.orm import session
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"]

)
database_models.Base.metadata.create_all(bind = engine)
@app.get("/")
def greet():
    return "new to server" 
products = [
    Product(id=1,name="phone",price =99,quantity = 10),
    Product(id =2,name="laptop",price=999,quantity=9),
     Product(id=3,name="earbuds",price =99,quantity = 12)
]
def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()


def init_db():
    db = Session()
    count = db.query(database_models.Product).count()

    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))

        db.commit()

init_db()           

@app.get("/products") 
def get_all_products(db:session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    
    return db_products

@app.get("/product/{id}")
def get_product_by_id(id:int ,db:session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
   
    if db_product:
            return db_product
    return "product not found"

@app.post("/product")
def add_product(product:Product ,db:session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/product")
def update_product(id:int,product:Product,db:session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "product updated"
    else:
        return "product not found"


@app.delete("/product")
def delete_product(id:int,product:Product,db:session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product deleted"
    else:
        return "product not found"
