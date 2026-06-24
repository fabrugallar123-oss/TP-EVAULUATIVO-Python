from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.autos import router

app = FastAPI(title="Concesionaria de Autos")


origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://127.0.0.1:5501",
    "http://localhost:5501",
]

# 3. Le aplicamos las reglas a la aplicación FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    router,
    prefix="/autos",
    tags=["Autos"]
)