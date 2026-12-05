# from pydantic import BaseModel
# class chatResponse(BaseModel):
#     message:str
#     tokens_used:int
#     model_name:str
#     success:bool


# valid=chatResponse(
#     message="Hi How are u",
#     tokens_used=40,
#     model_name="GPT6.0",
#     success=True
# )

# print(valid)

# invalid=chatResponse(
#     message="hi",
#     tokens_used="hello",
#     model_name="ff",
#     success=True
# )

# print(invalid)


# 2- ChatRequest_model ->>> Field validation
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    user_msg:str=Field(min_length=1)
    temp:float=Field(ge=0,le=2)
    max_token:int=Field(ge=1, le=4096)

valid=ChatRequest(
    user_msg="hi",
    temp=0.7,
    max_token=8
)

print(valid)
    