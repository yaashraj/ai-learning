from pydantic import BaseModel, Field, ValidationError

class Employee(BaseModel):
    name:str=Field(min_length=2)
    age:int=Field(ge=18, le=60)
    salary:int=Field(gt=0)
    experience:float=Field(ge=0, le=40)
    
valid_employee={
    "name":"Yash",
    "age":22,
    "salary":23000,
    "experience":1
}

employee1=Employee.model_validate(valid_employee)
print(employee1)

invalid_employee={
    "name":"Anjali",
    "age":22,
    "salary":1.2,
    "experience":2
}

try:
    employee2=Employee.model_validate(invalid_employee)
    print(employee2)
except ValidationError as e:
    print(e.errors())
    
print(employee1.model_dump())
print(employee1.model_dump_json())
        