# Workout API

API de competição de CrossFit desenvolvida com **FastAPI**, para gerenciar atletas, categorias e centros de treinamento.

## Estrutura

A estrutura do projeto é organizada da seguinte forma:

```
app/
│ ├─ main.py
│ ├─ models.py
│ ├─ schemas.py
│ └─ database.py
├─ requirements.txt
└─ README.md
```

## Como rodar

1. Criar e ativar o ambiente virtual:

```bash
python -m venv venv
# Windows (cmd)
venv\Scripts\activate
# Linux/Mac/Git Bash
source venv/Scripts/activate
```

uvicorn app.main:app --reload

2. Instalar as dependências:

```bash
pip install -r requirements.txt
```
