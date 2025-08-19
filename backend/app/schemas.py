from typing import List, Dict, Optional
from pydantic import BaseModel

class FacetValueOut(BaseModel):
    id: int
    facet_name: str
    facet_value: str
    class Config:
        from_attributes = True

class VariantOut(BaseModel):
    id: int
    facets: List[FacetValueOut] = []
    class Config:
        from_attributes = True

class ProductOut(BaseModel):
    id: int
    product_id: str
    name: str
    brand: str
    variants: List[VariantOut] = []
    class Config:
        from_attributes = True

class FacetCreate(BaseModel):
    facet_name: str

class FacetUpdate(BaseModel):
    facet_name: str

class AssignFacet(BaseModel):
    facet_name: str
    facet_value: str

class MergeRequest(BaseModel):
    target_product_id: int
    source_product_ids: List[int]
