from sqlalchemy.orm import Session
from sqlalchemy import select, update, delete
from . import models

def list_products(db: Session):
    products = db.execute(select(models.Product)).scalars().all()
    for p in products:
        for v in p.variants:
            _ = v.facet_values
    return products

def get_or_create_facet(db: Session, name: str) -> models.Facet:
    facet = db.execute(select(models.Facet).where(models.Facet.facet_name == name)).scalar_one_or_none()
    if not facet:
        facet = models.Facet(facet_name=name)
        db.add(facet)
        db.commit()
        db.refresh(facet)
    return facet

def rename_facet(db: Session, facet_id: int, new_name: str) -> models.Facet:
    facet = db.get(models.Facet, facet_id)
    if not facet:
        return None
    facet.facet_name = new_name
    db.commit()
    db.refresh(facet)
    return facet

