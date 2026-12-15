from pydantic import BaseModel

class User(BaseModel):
    name:str
    age:int
    
class Message(BaseModel):
    text:str
    token:int
    
class Chat(BaseModel):
    user:User
    message:Message
    
valid= Chat(
    user={
        "name":"Yash",
        "age":20
    },
    message={
        "text":"I want to learn AI",
        "token":10
    }
)

print(valid)
# print(valid.user.name)

data= valid.model_dump()
print(data)

json_data=valid.model_dump_json()
print(json_data)




class Product(BaseModel):
    name:str
    price:int

class Customer(BaseModel):
    name:str
    email:str
    
class Order(BaseModel):
    customer:Customer
    product:Product
    quantity:int

valid_order=Order(
    customer={
        "name":"Yash",
        "email":"yash@gmail.com"
    },
    
    product={
        "name":"Laptop",
        "price":50000
    },
    
    quantity=10
)

print(valid_order)
print(valid_order.model_dump())
print(valid_order.model_dump_json())