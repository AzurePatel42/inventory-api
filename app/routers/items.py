from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.item import ItemCreate, ItemRead, ItemUpdate
from app.crud.item_crud import item_crud


router = APIRouter(prefix="/items", tags=["Items"])


@router.post("/", response_model=ItemRead, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate, db: Session = Depends(get_db)):
    existing = item_crud.get_by_sku(db, payload.sku)
    if existing:
        raise HTTPException(status_code=400, detail="SKU already exists")

    return item_crud.create(db, payload)


@router.get("/", response_model=list[ItemRead])
def list_items(db: Session = Depends(get_db)):
    return item_crud.get_all(db)


@router.get("/{item_id}", response_model=ItemRead)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = item_crud.get_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.put("/{item_id}", response_model=ItemRead)
def update_item(item_id: int, payload: ItemUpdate, db: Session = Depends(get_db)):
    item = item_crud.get_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    return item_crud.update(db, item, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = item_crud.get_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    item_crud.delete(db, item)
    return None
