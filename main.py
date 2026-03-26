from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
import models, schemas, crud

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# GET vendors
@app.get("/vendors")
def get_vendors(db: Session = Depends(get_db)):
    return db.query(models.Vendor).all()

# GET products
@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

# CREATE PO
@app.post("/orders")
def create_order(po: schemas.POCreate, db: Session = Depends(get_db)):
    total = crud.calculate_total(po.items)

    new_po = models.PurchaseOrder(
        ref="PO-NEW",
        vendor_id=po.vendor_id,
        status=po.status,
        total=total
    )

    db.add(new_po)
    db.commit()
    db.refresh(new_po)

    for item in po.items:
        db.add(models.OrderItem(
            order_id=new_po.id,
            product_id=item.product_id,
            quantity=item.quantity,
            unit_price=item.unit_price
        ))

    db.commit()
    return {"msg": "PO Created", "total": total}