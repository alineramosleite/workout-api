from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
import uuid

class Categoria(Base):
    __tablename__ = 'categorias'
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, unique=True, index=True)

class CentroTreinamento(Base):
    __tablename__ = 'centros_treinamento'
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, unique=True, index=True)
    endereco = Column(String)
    proprietario = Column(String)

class Atleta(Base):
    __tablename__ = 'atletas'
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    nome = Column(String)
    cpf = Column(String, unique=True, index=True)
    idade = Column(Integer)
    peso = Column(Float)
    altura = Column(Float)
    sexo = Column(String)
    centro_treinamento_id = Column(Integer, ForeignKey('centros_treinamento.id'))
    categoria_id = Column(Integer, ForeignKey('categorias.id'))

    centro_treinamento = relationship("CentroTreinamento")
    categoria = relationship("Categoria")
