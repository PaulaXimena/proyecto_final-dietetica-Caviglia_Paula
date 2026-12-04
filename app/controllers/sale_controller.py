import sqlite3
from typing import List, Dict
from app.models.sale import SaleModel

class SaleController:

    @staticmethod
    def list_sales(conn: sqlite3.Connection):
        return SaleModel.get_all(conn)

    @staticmethod
    def create_sale(conn: sqlite3.Connection, customer_id: int, items: List[Dict]):
        sale_id = SaleModel.create_transaction(conn, customer_id, items)
        return {"message": "Venta procesada exitosamente", "sale_id": sale_id}