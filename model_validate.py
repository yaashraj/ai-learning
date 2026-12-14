from pydantic import BaseModel, Field, ValidationError

class Student(BaseModel):
    name:str
    age:int=Field(ge=18)
    marks:float=Field(ge=0, le=100)
    
student_data={
    "name":"Yash",
    "age":22,
    "marks":34.3
}

student=Student.model_validate(student_data)

print(student)
print(type(student))
print(student.name)

student_data1={
    "name":"Anjali",
    "age":22,
    "marks":120
}
try:
    student1=Student.model_validate(student_data1)
    print(student1)
except ValidationError as e:
    print(e.errors())
    
