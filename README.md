# MyApp

Flask API-only service with ChromaDB, LangChain, and auto-generated Swagger (OpenAPI 3) from DTOs.

## Setup
1. run: `python -m venv venv`
2. run: `source ./venv/bin/activate`
3. Copy `.env.example` to `.env` and **set vars**
4. `pip install -r requirements.txt`
5. `flask --app=run run --reload`


## Format codes
 ```shell
  ruff format
```

## Fix errors
```shell
ruff check --fix
```

## Swagger UI

Visit `http://localhost:5000/docs` for interactive API docs.