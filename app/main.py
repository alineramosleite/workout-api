from fastapi import FastAPI, HTTPException, Query
from sqlalchemy.orm import Session
from fastapi_pagination import Page, add_pagination, paginate
from database import SessionLocal, engine
from models import Base, Atleta
from schemas import AtletaCreate, AtletaResponse
import crud

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/atletas/", response_model=Page[AtletaResponse])
def listar_atletas(nome: Optional[str] = None, cpf: Optional[str] = None):
    db = SessionLocal()
    query = db.query(Atleta)
    if nome:
        query = query.filter(Atleta.nome.ilike(f"%{nome}%"))
    if cpf:
        query = query.filter(Atleta.cpf == cpf)
    return paginate(query.all())

app.post("/atletas/")
def criar_atleta(atleta: AtletaCreate):
    db = SessionLocal()
    novo_atleta = Atleta(**atleta.dict())
    db.add(novo_atleta)
    try:
        db.commit()
        db.refresh(novo_atleta)
        return novo_atleta
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=303,
            detail=f"Já existe um atleta cadastrado com o cpf: {atleta.cpf}"
        )

add_pagination(app)
