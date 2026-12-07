from dataclasses import dataclass
from pydantic import BaseModel

@dataclass
class ChatRequest:
    user_message: str
    temperature: float
    max_tokens: int


class ChatRequestModel(BaseModel):
    user_message: str
    temperature: float
    max_tokens: int


# Dataclass
data = ChatRequest(
    user_message="Hello",
    temperature="hello",
    max_tokens=-10
)

print("Dataclass:", data)


# Pydantic
model = ChatRequestModel(
    user_message="Hello",
    temperature="hello",
    max_tokens=-10
)

print("Pydantic:", model)