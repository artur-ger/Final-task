import uuid  # ← добавлен импорт uuid
from sqlalchemy import UUID, Column, String, ForeignKey
from sqlalchemy.orm import relationship  # ← добавлен импорт relationship
from .base import Base, BaseModelMixin


class User(Base, BaseModelMixin):
    __tablename__ = "users"

    # uuid уже определен в BaseModelMixin
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)

    posts = relationship("Post", back_populates="user", cascade="all, delete-orphan")