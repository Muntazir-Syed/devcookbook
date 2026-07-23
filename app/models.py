from pydantic import BaseModel


class Recipe(BaseModel):
    title: str
    language: str
    category: str
    description: str
    code: str