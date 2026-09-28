from fastapi import FastAPI, Request
from mockdata import products


app=FastAPI()


@app.get("/")
def home():
     return {"Message":"Welcome to FastApi"}

@app.get('/products')
def get_prodoct():
     return products
#pathparams
@app.get("/products/{product_id}")
def get_one_product(product_id:int):
     # if prdoduct available with id , retrun products else retrun  error message 
     for onePrduct in products:
          if onePrduct.get("id") == product_id:
               return onePrduct

          return{
               "error" : "product not found for this ID"
          }

#query params
@app.get("/greet")
def greet_user(name:str,age:int):
     return{
          "greet": f"Hello {name } you are is {age}"
     }

@app.get("/reqgreet")
def greet_userreq(request :Request):
    query_params= print(request.query_params)
    print(query_params)
    return{
          "greet": f"Hello {query_params.get("name") } you are is {query_params.get('age')}"
     }