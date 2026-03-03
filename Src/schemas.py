#we wanna define the type of data that we wanna accept in our endpoint 
from pydantic import BaseModel
class PostCreate(BaseModel):
    title: str
    content: str