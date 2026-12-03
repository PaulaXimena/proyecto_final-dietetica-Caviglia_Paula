import sqlite3
from fastapi import HTTPException, status
from app.models.customer import CustomerModel
from app.views import CustomerCreate, CustomerUpdate

class CustomerController:

    @staticmethod
    def list_customers(conn: sqlite3.Connection):
        rows = CustomerModel.get_all(conn)
        return [dict(row) for row in rows]

    @staticmethod
    def search_by_dni(conn: sqlite3.Connection, dni: str):
        row = CustomerModel.get_by_dni(conn, dni)
        if not row:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"No existe un cliente con DNI {dni}."
            )
        return dict(row)

    @staticmethod
    def create_customer(conn: sqlite3.Connection, data: CustomerCreate):
        try:
            new_id = CustomerModel.create(conn, data.name, data.dni, data.email, data.phone, data.active)
        except sqlite3.IntegrityError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Ya existe un cliente con DNI {data.dni}."
            )
        return {**data.model_dump(), "id": new_id}

    @staticmethod
    def update_customer(conn: sqlite3.Connection, customer_id: int, data: CustomerUpdate):
        try:
            updated = CustomerModel.update(conn, customer_id, data.name, data.dni, data.email, data.phone, data.active)
        except sqlite3.IntegrityError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Ya existe un cliente con DNI {data.dni}."
            )
        if not updated:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Cliente con ID {customer_id} no se encuentra."
            )
        return {**data.model_dump(), "id": customer_id}

    @staticmethod
    def delete_customer(conn: sqlite3.Connection, customer_id: int):
        try:
            deleted = CustomerModel.delete(conn, customer_id)
        except sqlite3.IntegrityError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No se puede eliminar un cliente con una venta asociada"
            )
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cliente no encontrado"
            )
        return {"detail": "Cliente eliminado"}