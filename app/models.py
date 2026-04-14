from sqlalchemy import Column, Integer, String, Text
from datetime import datetime
from app.database import Base

class Painting(Base):
    __tablename__ = "paintings"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    artist = Column(String(200), nullable=False)
    year = Column(Integer, nullable=True)
    description = Column(Text, nullable=True)
    image_filename = Column(String(500), nullable=False)
    created_at = Column(String(50), default=lambda: datetime.now().isoformat())