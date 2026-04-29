from pydantic import BaseModel
from datetime import date


class Contact(BaseModel):
    id: int
    name: str
    birthdate: date
    company: str