from models.book_model import BookModel
from models.promotion_model import PromotionModel
from models.category_model import CategoryModel
from PyQt6.QtWidgets import QTableWidgetItem, QMessageBox, QHeaderView
from PyQt6.QtCore import Qt
from models.rental_model import RentalModel

class AdminController:

    def __init__(self, window):

        self.window = window
        self.ui = window.ui
        self.db = window.db

        # Models
        self.book_model = BookModel(self.db)
        self.promo_model = PromotionModel(self.db)
        self.rental_model = RentalModel(self.db)
        self.category_model = CategoryModel(self.db) 

        # Setup
        self.setup_promo_events()
        self.setup_ui()
        self.load_promos()
       
        self.ui.tablePromotions.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        

    # =====================================================
    # UI CONFIG
    # =====================================================

    def setup_ui(self):

        self.ui.txtCode.setPlaceholderText("Nhập mã giảm giá")
        self.ui.spinValue.setToolTip("Giá trị giảm")
        self.ui.spinMinOrder.setToolTip("Đơn tối thiểu để áp dụng")

        self.ui.tablePromotions.setColumnWidth(0, 120)
        self.ui.tablePromotions.setColumnWidth(1, 100)

    # =====================================================
    # EVENTS
    # =====================================================

    def setup_promo_events(self):

        self.ui.btnAddPromo.clicked.connect(self.add_promo)
        self.ui.btnDeletePromo.clicked.connect(self.delete_promo)

    # =====================================================
    # LOAD PROMOS
    # =====================================================

    def load_promos(self):

        data = self.promo_model.get_all_promos()
        self.ui.tablePromotions.setRowCount(0)

        for row, item in enumerate(data):

            self.ui.tablePromotions.insertRow(row)

            code_item = QTableWidgetItem(item["code"])
            code_item.setData(Qt.ItemDataRole.UserRole, item["id"])

            self.ui.tablePromotions.setItem(row, 0, code_item)
            self.ui.tablePromotions.setItem(row, 1, QTableWidgetItem(item["discount_type"]))
            self.ui.tablePromotions.setItem(row, 2, QTableWidgetItem(str(item["discount_value"])))
            self.ui.tablePromotions.setItem(row, 3, QTableWidgetItem(str(item["min_order"])))
            self.ui.tablePromotions.setItem(row, 4, QTableWidgetItem(item["expiry_date"]))
            self.ui.tablePromotions.setItem(row, 5, QTableWidgetItem(str(item["usage_limit"])))

    # =====================================================
    # ADD PROMO
    # =====================================================

    def add_promo(self):

        code = self.ui.txtCode.text().strip().upper()

        if not code:
            QMessageBox.warning(self.window, "Lỗi", "Vui lòng nhập mã!")
            return

        ok, msg = self.promo_model.create_promo(
            code,
            self.ui.comboType.currentText(),
            self.ui.spinValue.value(),
            self.ui.spinMinOrder.value(),
            self.ui.dateExpiry.date().toString("yyyy-MM-dd"),
            self.ui.spinLimit.value()
        )

        if ok:
            QMessageBox.information(self.window, "Thành công", msg)
            self.clear_form()
            self.load_promos()
        else:
            QMessageBox.warning(self.window, "Lỗi", msg)

    # =====================================================
    # DELETE PROMO
    # =====================================================

    def delete_promo(self):

        row = self.ui.tablePromotions.currentRow()

        if row < 0:
            QMessageBox.warning(self.window, "Lỗi", "Chọn mã để xoá!")
            return

        code_item = self.ui.tablePromotions.item(row, 0)
        promo_id = code_item.data(Qt.ItemDataRole.UserRole)

        reply = QMessageBox.question(
            self.window,
            "Xác nhận",
            "Bạn có chắc muốn xoá mã này?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            self.promo_model.delete_promo(promo_id)
            self.load_promos()

    # =====================================================
    # CLEAR FORM
    # =====================================================

    def clear_form(self):

        self.ui.txtCode.clear()
        self.ui.spinValue.setValue(0)
        self.ui.spinMinOrder.setValue(0)
        self.ui.spinLimit.setValue(1)

    # =====================================================
    # BOOK FUNCTIONS (giữ nguyên)
    # =====================================================

    def load_books(self, keyword=""):
        if keyword:
            return self.book_model.search_books(keyword)
        return self.book_model.get_all_books()

    def get_books_by_category(self, category):
        return self.book_model.get_books_by_category(category)

    def add_book(self, title, category, author, publisher,
                 price, rental_price, quantity, year=None):

        if title == "":
            return False, "Tên sách không được để trống"

        return self.book_model.add_book(
            title, category, author, publisher,
            price, rental_price, quantity, year
        )

    def update_book(self, book_id, title, category, author,
                    publisher, price, rental_price, quantity, year=None):

        return self.book_model.update_book(
            book_id, title, category, author,
            publisher, price, rental_price, quantity, year
        )

    def delete_book(self, book_id):
        if self.rental_model.has_unreturned_book(book_id):
            return False, "Không thể xóa! Sách đang được thuê và chưa trả."

        return self.book_model.delete_book(book_id)

    # =====================================================
    # CATEGORY FUNCTIONS
    # =====================================================

    def get_all_categories(self):
        """Get all categories"""
        return self.category_model.get_all_categories()

    def add_category(self, name):
        """Add a new category"""
        return self.category_model.add_category(name)

    def update_category(self, category_id, name):
        """Update an existing category"""
        return self.category_model.update_category(category_id, name)

    def delete_category(self, category_id):
        """Delete a category"""
        return self.category_model.delete_category(category_id)

    def load_customers(self, keyword=""):
        return self.db.get_customers(keyword)

    def delete_customer(self, phone):
        return self.db.delete_customer(phone)