from sqlalchemy.orm import Mapped, mapped_column
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import UserMixin

from databases.databases import db

class User(UserMixin,db.Model):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(autoincrement=True,
                                    unique=True,
                                    primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)  
    role: Mapped[str] = mapped_column(nullable=False)
    access: Mapped[str] = mapped_column(nullable=False)
    email: Mapped[str] = mapped_column(nullable=False)
    phone: Mapped[str] = mapped_column(nullable=False)
    password_hash: Mapped[str] = mapped_column(unique=True,nullable=False)
    dni: Mapped[str] = mapped_column(unique=True,default='N/A')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    def check_password(self, password):
        return check_password_hash(self.password_hash(password))