from sqlalchemy import Column, Integer, String, Boolean, Text
from .database import Base

class Ingredient(Base):
    __tablename__ = "ingredients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), index=True) # Removed unique=True to allow same name in diff categories
    common_names = Column(String(500))  # Stored as comma-separated string
    hazard_score = Column(Integer)
    description = Column(Text)
    concerns = Column(Text)
    is_restricted = Column(Boolean, default=False)
    category = Column(String(50), default="shampoo", index=True) # 'shampoo' or 'toothpaste'
