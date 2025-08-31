from pydantic import BaseModel
from typing import Optional

class AtletaBase(BaseModel):
    nome: str
    cpf: str
    idade: int
    peso: float
    altura: float
    sexo: str
    centro_treinamento_id: int
    categoria_id: int

class AtletaCreate(AtletaBase):
    pass

class AtletaResponse(AtletaBase):
    id: str
    centro_treinamento: str
    categoria: str

    class Config:
        orm_mode = True
