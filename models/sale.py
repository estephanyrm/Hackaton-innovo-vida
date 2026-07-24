from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Column, Integer
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import UserMixin

from databases.databases import db
from models.customer import Customer

class Sale(UserMixin, db.Model):
    __tablename__ = "sale"

    id: Mapped[int] = mapped_column(autoincrement=True,
                                    unique=True
                                    ,primary_key=True)
    item: Mapped[str] = mapped_column(nullable=False) 
    price: Mapped[float] = mapped_column(nullable=False)
    date: Mapped[str] = mapped_column(nullable=False)
    category: Mapped[str] = mapped_column(nullable=False)
    
    customer_id = Column(Integer, ForeignKey("customer.id"))
