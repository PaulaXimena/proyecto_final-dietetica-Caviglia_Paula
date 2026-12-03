from fastapi import APIRouter, Depends, status
import sqlite3
from typing import List

from app.database import get_db_connection
from app.controllers.customer_controller import CustomerController
from app.views import CustomerCreate, CustomerUpdate, CustomerResponse

router = APIRouter(prefix="/customers", tags=["Customers"])

@router.get("/", response_model=List[CustomerResponse])
def get_customers(db: sqlite3.Connection = Depends(get_db_connection)):
    return CustomerController.list_customers(db)

# Desafío A: búsqueda por DNI (va ANTES de las rutas con /{customer_id})
@router.get("/search", response_model=CustomerResponse)
def search_customer(dni: str, db: sqlite3.Connection = Depends(get_db_connection)):
    return CustomerController.search_by_dni(db, dni)

@router.post("/", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_customer(data: CustomerCreate, db: sqlite3.Connection = Depends(get_db_connection)):
    return CustomerController.create_customer(db, data)

@router.put("/{customer_id}", response_model=CustomerResponse)
def update_customer(customer_id: int, data: CustomerUpdate, db: sqlite3.Connection = Depends(get_db_connection)):
    return CustomerController.update_customer(db, customer_id, data)

@router.delete("/{customer_id}")
def delete_customer(customer_id: int, db: sqlite3.Connection = Depends(get_db_connection)):
    return CustomerController.delete_customer(db, customer_id)