import uuid
from sqlalchemy import Column, ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from .base import Base, BaseModelMixin

class Media(Base, BaseModelMixin):
    __tablename__ = "media"

    # uuid уже определен в BaseModelMixin
    post_id = Column(UUID(as_uuid=True), ForeignKey("posts.uuid", ondelete="CASCADE"), nullable=False)
    url = Column(String, nullable=False)
    caption = Column(String, nullable=True)
    media_type = Column(String, nullable=False)  # "image", "video"
    
    # Обратная связь с постом
    post = relationship("Post", back_populates="media_items")