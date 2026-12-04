import requests
from typing import List, Dict, Optional, Tuple

API_CUSTOMERS_URL = "http://127.0.0.1:8000/customers"

class CustomerService:
    @staticmethod
    def get_all() -> Tuple[Optional[List[Dict]], Optional[str]]:
        try:
            res = requests.get(f"{API_CUSTOMERS_URL}/", timeout=5)
            if res.status_code == 200:
                return res.json(), None
            return None, res.json().get("detail", "Error cargando clientes")
        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}"

    @staticmethod
    def search_by_dni(dni: str) -> Tuple[Optional[Dict], Optional[str]]:
        try:
            res = requests.get(f"{API_CUSTOMERS_URL}/search", params={"dni": dni}, timeout=5)
            if res.status_code == 200:
                return res.json(), None
            return None, res.json().get("detail", "Cliente no encontrado")
        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}"

    @staticmethod
    def create(name: str, dni: str, email: str, phone: str) -> Tuple[Optional[Dict], Optional[str]]:
        try:
            payload = {"name": name, "dni": dni, "email": email, "phone": phone, "active": True}
            res = requests.post(f"{API_CUSTOMERS_URL}/", json=payload, timeout=5)
            if res.status_code == 201:
                return res.json(), None
            return None, res.json().get("detail", "Error creando cliente")
        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}"

    @staticmethod
    def update(customer_id: int, data: Dict) -> Tuple[Optional[Dict], Optional[str]]:
        try:
            res = requests.put(f"{API_CUSTOMERS_URL}/{customer_id}", json=data, timeout=5)
            if res.status_code == 200:
                return res.json(), None
            return None, res.json().get("detail", "Error actualizando cliente")
        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}"

    @staticmethod
    def delete(customer_id: int) -> Tuple[bool, Optional[str]]:
        try:
            res = requests.delete(f"{API_CUSTOMERS_URL}/{customer_id}", timeout=5)
            if res.status_code == 200:
                return True, None
            return False, res.json().get("detail", "No se puede eliminar")
        except requests.exceptions.RequestException as e:
            return False, f"Error de red: {e}"