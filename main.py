from fastapi import FastAPI, Request
from mockdata import products
from dtos import ProductDTO

app=FastAPI()


@app.get("/")
def home():
     return {"Message":"Welcome to FastApi"}
## body , headers -request headers, query params 
#differnt  type of HTTP Methods 

@app.post("/create_products")
def create_products(body:ProductDTO):
     # using  model dump i got the data in this format {'id': 3, 'title': 'Anurag ', 'price': 1, 'count': 1}
     product_data=body.model_dump()
     # append means store in specific file 
     products.append(product_data)
     print(product_data)
     return{
             "Status": "Product Created Sucessfully ", "data":product_data
     }

@app.put("/update_product/{product_id}")
def update_product(product_data: ProductDTO, product_id: int):

    # enumerate gives index + data
    for index, oneProduct in enumerate(products):

        if oneProduct.get("id") == product_id:

            products[index] = product_data.model_dump()

            return {
                "status": "Product Updated Successfully",
                "product": products[index]
            }

    return {
        "error": "Product Not Found"
    }

@app.delete("/delete_product/{product_id}")
def delete_product(product_id: int):

    for index, oneProduct in enumerate(products):

        if oneProduct.get("id") == product_id:

            deleted_product = products.pop(index)

            return {
                "status": "Product Deleted Successfully",
                "product": deleted_product
            }

    return {
        "error": "Product Not Found"
    }
#     validate data DTOS .


### How to call different Methods 