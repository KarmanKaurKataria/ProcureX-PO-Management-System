from sqlalchemy import Column, Integer, String, Float, ForeignKey
from database import Base

class Vendor(Base):
    __tablename__ = "vendors"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    contact = Column(String)
    rating = Column(Integer)

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    sku = Column(String)
    category = Column(String)
    price = Column(Float)
    stock = Column(Integer)

class PurchaseOrder(Base):
    __tablename__ = "purchase_orders"
    id = Column(Integer, primary_key=True)
    ref = Column(String)
    vendor_id = Column(Integer, ForeignKey("vendors.id"))
    status = Column(String)
    total = Column(Float)

class OrderItem(Base):
    __tablename__ = "order_items"
    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey("purchase_orders.id"))
    product_id = Column(Integer)
    quantity = Column(Integer)
    unit_price = Column(Float)