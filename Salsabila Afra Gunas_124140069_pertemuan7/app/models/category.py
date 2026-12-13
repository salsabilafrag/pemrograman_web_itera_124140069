from sqlalchemy import Column, DateTime, Integer, String, func
from sqlalchemy.orm import relationship

from .base import Base


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    description = Column(String(255))
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    # Satu kategori memiliki banyak buku
    books = relationship("Book", back_populates="category", order_by="Book.id")
