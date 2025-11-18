from pydantic import BaseModel
from typing import Optional, List

class Developer(BaseModel):
    name:str
    exerience: Optional[int]= None

class Project(BaseModel):
    title:str
    description: Optional[str]= None
    languages: Optional[List][str]= []
    lead_developer: Developer