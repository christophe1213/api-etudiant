from typing import Optional
from sqlmodel import Field, SQLModel

class Etudiant(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nom: str
    prenom: str
    email: str
    age: int
