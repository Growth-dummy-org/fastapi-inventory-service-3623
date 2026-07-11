from pydantic import BaseModel


class Inventory(BaseModel):
    id: int
    name: str
    done: bool = False
    notes: str | None = None
