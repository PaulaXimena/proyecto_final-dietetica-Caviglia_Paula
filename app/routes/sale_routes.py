from fastapi import APIRouter, Depends, status
import sqlite3
from typing import List

from app.database import get_db_connection
from app.controllers.sale_controller import SaleController
from app.views import SaleCreate, SaleResponse

router = APIRouter(prefix="/sales", tags=["Sales"])

@router.get("/", response_model=List[SaleResponse])
def get_sales(db: sqlite3.Connection = Depends(get_db_connection)):
    return SaleController.list_sales(db)

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_sale(data: SaleCreate, db: sqlite3.Connection = Depends(get_db_connection)):
    items_dicts = [i.model_dump() for i in data.items]
    return SaleController.create_sale(db, data.customer_id, items_dicts)