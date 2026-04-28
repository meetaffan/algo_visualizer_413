from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.algorithms import router

app = FastAPI(
    title="Algo Visualizer API",
    description="Step-by-step DSA algorithm visualizer backend",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/")
def root():
    return {"status": "ok", "message": "Algo Visualizer API is running"}
