from sqlalchemy import Column, Integer, String, Text
from database import Base

class Image(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(Text, nullable=False)
    tags = Column(String(255), nullable=True)
