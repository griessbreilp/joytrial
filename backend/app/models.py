from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    product_id = Column(String, unique=True, index=True)
    name = Column(String)
    brand = Column(String)

    variants = relationship("Variant", back_populates="product", cascade="all, delete")


class Variant(Base):
    __tablename__ = "variants"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey("products.id"))

    product = relationship("Product", back_populates="variants")
    facets = relationship("Facet", back_populates="variants")


class Facet(Base):
    __tablename__ = "facets"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    facet_name = Column(String)
    facet_value = Column(String)
    variants_id = Column(Integer, ForeignKey("variants.id"))

    variants = relationship("Variant", back_populates="facets")


