from sqlalchemy import Column, Integer, String, DateTime, func
from database import Base

class FormData(Base):
    __tablename__ = 'form_data'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    filename = Column(String, nullable=False)
    filepath = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
