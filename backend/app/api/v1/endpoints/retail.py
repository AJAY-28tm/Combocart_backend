from typing import Any, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps

router = APIRouter()

@router.get("/", response_model=List[schemas.RetailItem])
def read_retail_items(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    category: Optional[str] = None,
) -> Any:
    """
    Retrieve retail items.
    """
    if category:
        items = crud.retail.get_by_category(db, category=category, skip=skip, limit=limit)
    else:
        items = crud.retail.get_multi(db, skip=skip, limit=limit)
    return items

@router.post("/", response_model=schemas.RetailItem)
def create_retail_item(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.RetailItemCreate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new retail item.
    """
    if not current_user.is_superuser:
         raise HTTPException(status_code=400, detail="Not enough permissions")
    item = crud.retail.create(db, obj_in=item_in)
    return item

@router.get("/{item_id}", response_model=schemas.RetailItem)
def read_retail_item(
    *,
    db: Session = Depends(deps.get_db),
    item_id: str,
) -> Any:
    """
    Get retail item by ID.
    """
    item = crud.retail.get(db, id=item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
