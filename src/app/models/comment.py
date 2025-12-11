import uuid
from sqlalchemy import Column, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from .base import Base, BaseModelMixin

class Comment(Base, BaseModelMixin):
    __tablename__ = "comments"

    # uuid уже определен в BaseModelMixin
    post_id = Column(UUID(as_uuid=True), ForeignKey("posts.uuid", ondelete="CASCADE"), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.uuid", ondelete="CASCADE"), nullable=False)
    text = Column(Text, nullable=False)
    
    # Relationships
    post = relationship("Post")
    user = relationship("User")