from sqlalchemy.orm import Session
import models, schemas

# CREATE
def create_item(db: Session, item: schemas.ItemCreate):
    db_item = models.Item(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# READ ALL
def get_items(db: Session):
    return db.query(models.Item).all()

# READ ONE
def get_item(db: Session, item_id: int):
    return db.query(models.Item).filter(models.Item.id == item_id).first()

# UPDATE
def update_item(db: Session, item_id: int, updated_item: schemas.ItemCreate):
    item = get_item(db, item_id)
    if not item:
        return None

    item.name = updated_item.name
    item.price = updated_item.price
    db.commit()
    db.refresh(item)
    return item

# DELETE
def delete_item(db: Session, item_id: int):
    item = get_item(db, item_id)
    if not item:
        return None

    db.delete(item)
    db.commit()
    return item