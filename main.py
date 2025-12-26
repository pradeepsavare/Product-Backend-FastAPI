from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import product_collection
from typing import List

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def greet():
    return "Hello welcome"

# products = [
#     Product(id=1, name="Phone", description="A smartphone", price=699.99, quantity=50),
#     Product(id=2, name="Laptop", description="A powerful laptop", price=999.99, quantity=30),
#     Product(id=3, name="Pen", description="A blue ink pen", price=1.99, quantity=100),
#     Product(id=4, name="Table", description="A wooden table", price=199.99, quantity=20)
# ]

@app.get("/products")
def get_all_products():
    products = list(product_collection.find({}, {"_id": 0}))
    return products

@app.get("/products/{id}")
def get_product_by_id(id: int):
     p = product_collection.find_one({"id": id}, {"_id": 0})
     if p:
         return p
     return {"message": "Product Not Found"}
    # for product in products:
    #     if product.id == id:
    #         return product        
    

@app.post("/products")
def add_product(product: Product):
    product_collection.insert_one(product.model_dump())
    return product

# in Para of postman add the id and then add data in row of body 
@app.put("/products/{id}")
def update_product(id: int,product: Product):
    result = product_collection.update_one(
        {"id": id},
        {"$set": product.model_dump()}
    )
    if result.matched_count == 0:
        return {"message": "No Product Found"}
    # for i in range(len(products)):
    #     if products[i].id == id:
    #         products[i] = product
    #         return "Product Updated Successfully" 
    return {"message": "Product Updated Successfully"}

# add the product id in para of postman for delete
@app.delete("/products/{id}")
def delete_product(id: int):
    result = product_collection.delete_one({"id": id})

    if result.deleted_count == 0:
        return {"message": "No Product Found"}
    
    # for i in range(len(products)):
    #     if products[i].id == id:
    #         del products[i]
    #         return "Product Deleted Successfully" 
    return {"message": "Product Deleted Successfully"}