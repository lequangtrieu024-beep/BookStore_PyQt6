# controllers/supplier_controller.py

class SupplierController:
    """Xử lý logic nghiệp vụ cho Nhà cung cấp."""

    def __init__(self, view):
        self.view = view
        self.db   = view.db          # dùng chung db instance từ AdminWindow

    # ── CRUD ─────────────────────────────────────────────────────────────────

    def load_suppliers(self, keyword=""):
        return self.db.get_suppliers(keyword)

    def add_supplier(self, name, phone, email, address, products):
        return self.db.add_supplier(name, phone, email, address, products)

    def update_supplier(self, supplier_id, name, phone, email, address, products):
        return self.db.update_supplier(
            supplier_id, name, phone, email, address, products
        )

    def delete_supplier(self, supplier_id):
        return self.db.delete_supplier(supplier_id)

    # ── HISTORY ──────────────────────────────────────────────────────────────

    def get_import_history(self, supplier_id):
        return self.db.get_import_history(supplier_id)