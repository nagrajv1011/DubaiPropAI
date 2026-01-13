from sqlalchemy import Column, Integer, Float, String
from app.core.database import Base

class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True)
    area = Column(String, index=True)  # Business Bay, Marina
    property_type = Column(String)
    size_sqft = Column(Float)
    bedrooms = Column(Integer)
    price_aed = Column(Float)
    rent_aed = Column(Float)
    latitude = Column(Float)
    longitude = Column(Float)