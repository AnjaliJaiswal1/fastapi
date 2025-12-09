from fastapi import FastAPI,HTTPException
from typing import Annotated,List
from pydantic import BaseModel

app=FastAPI()

class ProductModel(BaseModel):
    id:int
    name:str
    desc:str
    price:float
    image:str|None
    
class ProductUpdateModel(BaseModel):    
    name:str|None = None
    desc:str|None = None
    price:float|None = None
    image:str|None = None
    
products:List[ProductModel]=[]

@app.post('/product')
async def create_product(item:ProductModel):
   product= get_product_by_id(item.id)
   if product is not None:
       raise HTTPException(status_code=401,detail='product with same id is already there') 
   try:
        products.append(item)
        return {'code':200,'message':"Success"}
    
   except Exception as e:
        raise HTTPException(status_code=400,)
    

@app.get('/products')
async def getAllProducts():
    return products

@app.get('/product/{id}')
async def get_product_by_id(id:int):
   
    product=next((p for p in products if p.id==id),None)
    if product is not None:
         return product
    else:
        raise HTTPException(status_code=404,detail='No product found with this id')
    
@app.get('/allproducts')
async def get_all_products():
    return products

@app.put('/update_product/{id}')
async def update_product(product:ProductModel,id:int):
    currentproduct=get_product_by_id(id)
    products.remove(currentproduct)
    products.append(product)
    return products

@app.patch('/update_product/{id}')
async def update_product(item:ProductUpdateModel,id:int):
   product= get_product_by_id(id)
   if product is None:
       raise HTTPException(status_code=404, detail="Product not found")
   if product is not None:
          product.name=item.name if item.name is not None else product.name
          product.price=item.price if item.price is not None else product.price
          product.desc=item.desc if item.desc is not None else product.desc
          product.image=item.image if item.image is not None else product.image

   return product
    
def get_product_by_id(id:int):
    for p in products:
        if p.id==id:
            return p
        
    return None    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    