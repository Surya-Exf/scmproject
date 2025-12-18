# backend/main.py
from fastapi import FastAPI
from routes.shipments import router1


app = FastAPI(title="SCMXPertLite Backend")


app.include_router(router1)
@app.get("/")
def root():
    return {"status": "ok"}


