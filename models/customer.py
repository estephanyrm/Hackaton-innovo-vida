from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import UserMixin

from databases.databases import db
from models.product import Product

class Customer(UserMixin, db.Model):
    __tablename__ = "customer"

    id: Mapped[int] = mapped_column(autoincrement=True,
                                    unique=True,
                                    primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False) 
    age: Mapped[int]
    phone: Mapped[str] = mapped_column(nullable=False,unique=True)
    email: Mapped[str] = mapped_column(nullable=False)
    