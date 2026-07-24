from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import UserMixin

from databases.databases import db

class Product(UserMixin, db.Model):
    __tablename__ = "product"

    id: Mapped[int] = mapped_column(autoincrement=True,
                                    unique=True
                                    ,primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False) 
    price: Mapped[float] = mapped_column(nullable=False,
                                         default=100)
    category: Mapped[str] = mapped_column(nullable=False)
    status: Mapped[bool] = mapped_column(default=True)
    quantity: Mapped[int] = mapped_column(nullable=False)
    url: Mapped[str] = mapped_column(default="static/assets/default.png")