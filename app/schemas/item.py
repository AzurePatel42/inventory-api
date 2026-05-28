from pydantic import BaseModel


class ItemBase(BaseModel):
    name: str
    sku: str
    quantity: int
    price: float
    location: str | None = None


class ItemCreate(ItemBase):
    pass


class ItemUpdate(BaseModel):
    name: str | None = None
    sku: str | None = None
    quantity: int | None = None
    price: float | None = None
    location: str | None = None


class ItemRead(ItemBase):
    id: int

    class Config:
        from_attributes = True
