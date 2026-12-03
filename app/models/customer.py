import sqlite3
from typing import List, Optional

class CustomerModel:

    @staticmethod
    def get_all(conn: sqlite3.Connection) -> List[sqlite3.Row]:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, dni, email, phone, active FROM customers ORDER BY id DESC")
        return cursor.fetchall()

    @staticmethod
    def get_by_dni(conn: sqlite3.Connection, dni: str) -> Optional[sqlite3.Row]:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, dni, email, phone, active FROM customers WHERE dni = ?", (dni,))
        return cursor.fetchone()

    @staticmethod
    def create(conn: sqlite3.Connection, name: str, dni: str, email: Optional[str], phone: Optional[str], active: bool) -> int:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO customers (name, dni, email, phone, active) VALUES (?,?,?,?,?)", (name, dni, email, phone, active))
        conn.commit()
        return cursor.lastrowid

    @staticmethod
    def update(conn: sqlite3.Connection, customer_id: int, name: str, dni: str, email: Optional[str], phone: Optional[str], active: bool) -> bool:
        cursor = conn.cursor()
        cursor.execute("UPDATE customers SET name = ?, dni = ?, email = ?, phone = ?, active = ? WHERE id = ?", (name, dni, email, phone, active, customer_id))
        conn.commit()
        return cursor.rowcount > 0

    @staticmethod
    def delete(conn: sqlite3.Connection, customer_id: int) -> bool:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM customers WHERE id = ?", (customer_id,))
        conn.commit()
        return cursor.rowcount > 0