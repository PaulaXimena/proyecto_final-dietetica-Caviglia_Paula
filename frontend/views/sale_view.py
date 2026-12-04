import customtkinter as ctk
from tkinter import messagebox
from frontend.services.sale_service import SaleService
from frontend.services.customer_service import CustomerService
from frontend.services.product_service import ProductService
from frontend.config import COLORS

class SaleView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        self.grid_rowconfigure(0, weight=1)

        self.cart_items = []
        self.selected_customer = None   # cliente "fijado" (Desafío A)
        self.selected_product = None    # producto "fijado" (Desafío B)

        # Columna Izquierda: Generar Venta
        self.checkout_frame = ctk.CTkScrollableFrame(self, corner_radius=10)
        self.checkout_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(self.checkout_frame, text="Nueva Venta", font=ctk.CTkFont(size=18, weight="bold")).pack(padx=20, pady=(15, 10))

        # --- Desafío A: búsqueda de cliente por DNI ---
        ctk.CTkLabel(self.checkout_frame, text="1. Cliente", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20)

        customer_row = ctk.CTkFrame(self.checkout_frame, fg_color="transparent")
        customer_row.pack(padx=20, pady=5, fill="x")

        self.txt_dni = ctk.CTkEntry(customer_row, placeholder_text="DNI del cliente")
        self.txt_dni.pack(side="left", fill="x", expand=True)
        self.txt_dni.bind("<Return>", lambda event: self.search_customer())

        ctk.CTkButton(customer_row, text="Buscar", width=70, command=self.search_customer).pack(side="right", padx=(5, 0))

        self.lbl_customer = ctk.CTkLabel(self.checkout_frame, text="Ningún cliente seleccionado", text_color=COLORS["muted_text"], justify="left")
        self.lbl_customer.pack(anchor="w", padx=20, pady=(0, 10))

        # --- Desafío B: búsqueda de producto por nombre ---
        ctk.CTkLabel(self.checkout_frame, text="2. Producto", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20)

        product_row = ctk.CTkFrame(self.checkout_frame, fg_color="transparent")
        product_row.pack(padx=20, pady=5, fill="x")

        self.txt_product = ctk.CTkEntry(product_row, placeholder_text="Nombre del producto")
        self.txt_product.pack(side="left", fill="x", expand=True)
        self.txt_product.bind("<Return>", lambda event: self.search_product())

        ctk.CTkButton(product_row, text="Buscar", width=70, command=self.search_product).pack(side="right", padx=(5, 0))

        # Acá aparece el listado cuando la búsqueda trae más de un producto
        self.results_frame = ctk.CTkFrame(self.checkout_frame, fg_color="transparent")
        self.results_frame.pack(padx=20, fill="x")

        self.lbl_product = ctk.CTkLabel(self.checkout_frame, text="Ningún producto seleccionado", text_color=COLORS["muted_text"], justify="left")
        self.lbl_product.pack(anchor="w", padx=20, pady=(0, 5))

        self.txt_qty = ctk.CTkEntry(self.checkout_frame, placeholder_text="Cantidad")
        self.txt_qty.pack(padx=20, pady=5, fill="x")
        self.txt_qty.configure(state="disabled")
        self.txt_qty.bind("<Return>", lambda event: self.add_to_cart())

        btn_add = ctk.CTkButton(self.checkout_frame, text="Agregar al Carrito", command=self.add_to_cart, fg_color=COLORS["info"])
        btn_add.pack(padx=20, pady=5, fill="x")

        # --- Carrito ---
        self.cart_box = ctk.CTkTextbox(self.checkout_frame, height=100)
        self.cart_box.pack(padx=20, pady=8, fill="x")

        self.lbl_total = ctk.CTkLabel(self.checkout_frame, text="Total: $0.00", font=ctk.CTkFont(size=16, weight="bold"))
        self.lbl_total.pack(padx=20, pady=5)

        btn_process = ctk.CTkButton(self.checkout_frame, text="Confirmar Venta", command=self.process_sale, fg_color=COLORS["success"])
        btn_process.pack(padx=20, pady=(5, 15), fill="x")

        # Columna Derecha: Historial y Detalles
        self.history_frame = ctk.CTkFrame(self, corner_radius=10)
        self.history_frame.grid(row=0, column=1, padx=(0, 15), pady=15, sticky="nsew")

        ctk.CTkLabel(self.history_frame, text="Registro de Ventas", font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=15, pady=15)
        self.scroll = ctk.CTkScrollableFrame(self.history_frame)
        self.scroll.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        self.load_sales_history()

    # ---------- Desafío A ----------
    def search_customer(self):
        dni = self.txt_dni.get().strip()
        if not dni:
            self.lbl_customer.configure(text="⚠ Ingresá un DNI", text_color=COLORS["status_err"])
            return

        customer, err = CustomerService.search_by_dni(dni)
        if err:
            self.selected_customer = None
            self.lbl_customer.configure(text=f"⚠ {err}", text_color=COLORS["status_err"])
            return

        self.selected_customer = customer
        if customer["active"]:
            self.lbl_customer.configure(
                text=f"✔ Cliente fijado: {customer['name']}\nID: {customer['id']} | Estado: Activo",
                text_color=COLORS["status_ok"]
            )
        else:
            self.lbl_customer.configure(
                text=f"⚠ {customer['name']} (ID: {customer['id']})\nEstado: Inactivo - no puede comprar",
                text_color=COLORS["status_err"]
            )

    # ---------- Desafío B ----------
    def search_product(self):
        self.clear_results()
        name = self.txt_product.get().strip()
        if not name:
            self.lbl_product.configure(text="⚠ Ingresá un nombre", text_color=COLORS["status_err"])
            return

        products, err = ProductService.search_by_name(name)
        if err:
            self.unselect_product()
            self.lbl_product.configure(text=f"⚠ {err}", text_color=COLORS["status_err"])
            return

        if len(products) == 1:
            self.select_product(products[0])
            return

        # Más de un resultado: mostramos un listado para elegir
        self.unselect_product()
        self.lbl_product.configure(text=f"Se encontraron {len(products)} productos. Elegí uno:", text_color=COLORS["muted_text"])
        for p in products:
            ctk.CTkButton(
                self.results_frame,
                text=f"#{p['id']} {p['name']} - ${p['price']:.2f} (stock {p['stock']})",
                fg_color=COLORS["cancel"],
                hover_color=COLORS["cancel_hover"],
                anchor="w",
                command=lambda prod=p: self.select_product(prod)
            ).pack(fill="x", pady=2)

    def select_product(self, product: dict):
        self.clear_results()
        self.selected_product = product
        self.lbl_product.configure(
            text=f"✔ Producto: {product['name']}\nID: {product['id']} | Precio: ${product['price']:.2f} | Stock: {product['stock']}",
            text_color=COLORS["status_ok"]
        )
        self.txt_qty.configure(state="normal")
        self.txt_qty.delete(0, "end")
        self.txt_qty.focus()

    def unselect_product(self):
        self.selected_product = None
        self.txt_qty.delete(0, "end")
        self.txt_qty.configure(state="disabled")

    def clear_results(self):
        for w in self.results_frame.winfo_children():
            w.destroy()

    # ---------- Carrito ----------
    def add_to_cart(self):
        if not self.selected_product:
            messagebox.showwarning("Atención", "Primero buscá y seleccioná un producto")
            return

        qty_str = self.txt_qty.get().strip()
        if not qty_str.isdigit() or int(qty_str) <= 0:
            messagebox.showwarning("Atención", "Ingresá una cantidad válida")
            return

        qty = int(qty_str)
        prod = self.selected_product

        # Sumamos lo que ya está en el carrito de este mismo producto
        en_carrito = sum(i["quantity"] for i in self.cart_items if i["product_id"] == prod["id"])
        if qty + en_carrito > prod["stock"]:
            messagebox.showwarning("Stock insuficiente", f"Solo hay {prod['stock']} unidades de {prod['name']}")
            return

        subtotal = prod["price"] * qty
        self.cart_items.append({"product_id": prod["id"], "name": prod["name"], "quantity": qty, "price": prod["price"], "subtotal": subtotal})

        self.update_cart_display()
        self.txt_product.delete(0, "end")
        self.unselect_product()
        self.lbl_product.configure(text="Producto agregado. Podés buscar otro.", text_color=COLORS["muted_text"])

    def update_cart_display(self):
        self.cart_box.delete("1.0", "end")
        total = 0.0
        for item in self.cart_items:
            self.cart_box.insert("end", f"{item['name']} x{item['quantity']} = ${item['subtotal']:.2f}\n")
            total += item["subtotal"]
        self.lbl_total.configure(text=f"Total: ${total:.2f}")

    def process_sale(self):
        if not self.selected_customer:
            messagebox.showwarning("Atención", "Primero buscá un cliente por DNI")
            return
        if not self.selected_customer["active"]:
            messagebox.showwarning("Atención", "El cliente está inactivo y no puede comprar")
            return
        if not self.cart_items:
            messagebox.showwarning("Atención", "El carrito está vacío")
            return

        items_payload = [{"product_id": i["product_id"], "quantity": i["quantity"]} for i in self.cart_items]

        ok, err = SaleService.create_sale(self.selected_customer["id"], items_payload)
        if not ok:
            messagebox.showerror("Error", err)
            return

        messagebox.showinfo("Éxito", "Venta procesada con éxito")
        self.cart_items.clear()
        self.update_cart_display()
        self.load_sales_history()

    def load_sales_history(self):
        for w in self.scroll.winfo_children():
            w.destroy()

        sales, _ = SaleService.get_all()
        if not sales:
            return

        for s in sales:
            card = ctk.CTkFrame(self.scroll, corner_radius=8, fg_color=COLORS["bg_card"])
            card.pack(fill="x", padx=5, pady=5)

            ctk.CTkLabel(card, text=f"Venta #{s['id']} | Cliente: {s['customer_name']} | Fecha: {s['date']} | Total: ${s['total']:.2f}", font=ctk.CTkFont(size=13, weight="bold")).pack(anchor="w", padx=10, pady=(8, 4))

            details_text = " | ".join([f"{item['product_name']} (x{item['quantity']} a ${item['unit_price']:.2f})" for item in s["items"]])
            ctk.CTkLabel(card, text=f"Detalle: {details_text}", text_color=COLORS["muted_text"], font=ctk.CTkFont(size=12)).pack(anchor="w", padx=10, pady=(0, 8))

    def refresh(self):
        """Actualiza los datos de la vista al enfocarla."""
        # El stock pudo cambiar en otra pantalla: obligamos a buscar el producto de nuevo
        self.clear_results()
        self.unselect_product()
        self.lbl_product.configure(text="Ningún producto seleccionado", text_color=COLORS["muted_text"])
        # Volvemos a consultar el cliente fijado por si cambió su estado
        if self.selected_customer:
            self.search_customer()
        self.load_sales_history()