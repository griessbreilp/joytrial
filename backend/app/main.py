from pydantic import BaseModel
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import select
from . import models
from .database import engine, Base, get_db

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.on_event("startup")
def init_db():
    # Only for development! Remove in production
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:5172",
    "http://127.0.0.1:5172",
    "*"  # allow all origins for testing, restrict in production
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI"}

# -------------------------------
# Products
# -------------------------------
@app.get("/products")
def list_products(db: Session = Depends(get_db)):
    products = (
        db.execute(
            select(models.Product).options(
                joinedload(models.Product.variants).joinedload(models.Variant.facets)
            )
        )
        .unique()
        .scalars()
        .all()
    )
    return products


class FacetCreate(BaseModel):
    facet_name: str
    facet_value: str
    variant_id: int

# -------------------------------
# Facets
# -------------------------------
@app.post("/facets")
def add_facet(new_facet: FacetCreate, db: Session = Depends(get_db)):
    facet = models.Facet(facet_name=new_facet.facet_name, facet_value=new_facet.facet_value, variants_id = new_facet.variant_id)
    db.add(facet)
    db.commit()
    db.refresh(facet)
    print(new_facet)
    return facet


@app.delete("/variants/{variant_id}/facets/{facet_id}")
def remove_facet_from_variant(variant_id: int, facet_id: int, db: Session = Depends(get_db)):
    variant = db.get(models.Variant, variant_id)
    if not variant:
        raise HTTPException(status_code=404, detail="Variant not found")

    facet = db.get(models.Facet, facet_id)
    if not facet:
        raise HTTPException(status_code=404, detail="Facet not found")

    if facet in variant.facets:
        variant.facets.remove(facet)
        db.commit()
    return {"message": "Facet removed from variant"}

