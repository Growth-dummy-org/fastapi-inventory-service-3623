from fastapi import FastAPI

from . import store
from .models import Inventory

# build variant 1
app = FastAPI(title="Inventory service", version="0.1.1")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/inventorys")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/inventorys")
def create(item: Inventory):
    store.add(item.name)
    return item
