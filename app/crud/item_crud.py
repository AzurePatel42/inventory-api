from sqlalchemy.orm import Session
from app.models.item import Item
from app.schemas.item import ItemCreate, ItemUpdate


class ItemCRUD:
    def get_all(self, db: Session):
        return db.query(Item).all()

    def get_by_id(self, db: Session, item_id: int):
        return db.query(Item).filter(Item.id == item_id).first()

    def get_by_sku(self, db: Session, sku: str):
        return db.query(Item).filter(Item.sku == sku).first()

    def create(self, db: Session, payload: ItemCreate):
        item = Item(**payload.dict())
        db.add(item)
        db.commit()
        db.refresh(item)
        return item

    def update(self, db: Session, item: Item, payload: ItemUpdate):
        for field, value in payload.dict(exclude_unset=True).items():
            setattr(item, field, value)
        db.commit()
        db.refresh(item)
        return item

    def delete(self, db: Session, item: Item):
        db.delete(item)
        db.commit()


item_crud = ItemCRUD()
