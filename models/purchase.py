from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Column, Integer
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import UserMixin

from databases.databases import db
from models.supplier import Supplier
class Purchase(UserMixin, db.Model):
    __tablename__ = "purchase"

    id: Mapped[int] = mapped_column(autoincrement=True,
                                    unique=True,
                                    primary_key=True)
    item: Mapped[str] = mapped_column(nullable=False)
    quantity: Mapped[int] = mapped_column(nullable=False)
    date: Mapped[str] = mapped_column(nullable=False)
    
    supplier_id = Column(Integer, ForeignKey("supplier.id"))
