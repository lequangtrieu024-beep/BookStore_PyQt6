from datetime import datetime, timedelta

from dialogs.payment_dialog import BankTransferDialog, QRPaymentDialog
from dialogs.rent_cart_dialog import RentCartDialog
from dialogs.buy_cart_dialog import BuyCartDialog

from PyQt6 import QtGui
from PyQt6.QtWidgets import (
    QMessageBox, QTableWidgetItem, QTableWidget, QHeaderView,
    QInputDialog, QLineEdit
)
from PyQt6.QtCore import Qt

from models.cart_model import CartModel
from models.book_model import BookModel
from models.category_model import CategoryModel
from models.sale_model import SaleModel
from models.rental_model import RentalModel
from models.promotion_model import PromotionModel


class CustomerController:

    def __init__(self, window, user, login_window):

        self.window = window
        self.ui = window.ui
        self.user = dict(user) if hasattr(user, 'keys') and not isinstance(user, dict) else user
        self.login_window = login_window
        self.db = window.db

        # ================= CART DB =================
        self.cart_model = CartModel(self.db)

        self.buy_cart = self.cart_model.get_cart(self.user["id"], "BUY")
        self.rent_cart = self.cart_model.get_cart(self.user["id"], "RENT")

        # ================= MODELS =================
        self.book_model = BookModel(self.db)
        self.category_model = CategoryModel(self.db)
        self.sale_model = SaleModel(self.db)
        self.rental_model = RentalModel(self.db)
        self.promo_model = PromotionModel(self.db)


        self.window.ui.btnReturn.clicked.connect(self.return_book)
        

        # trạng thái promo
        self.current_discount = 0
        self.current_promo_code = None

        self.setup_tables()
        self.setup_events()
        self.reload_all()
        self.load_profile()




        # ==================================================
    # MESSAGE BOX HELPER
    # ==================================================

    def show_info(self, message):
        QMessageBox.information(self.window, "Thông báo", message)

    def show_error(self, message):
        QMessageBox.warning(self.window, "Lỗi", message)

    # ==================================================
    # SETUP TABLES
    # ==================================================

    def setup_tables(self):

        def style_table(table, stretch_col=0):
            table.setTextElideMode(Qt.TextElideMode.ElideNone)
            table.setAlternatingRowColors(True)
            table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
            table.setVerticalScrollMode(QTableWidget.ScrollMode.ScrollPerPixel)
            table.horizontalHeader().setSectionResizeMode(
                stretch_col, QHeaderView.ResizeMode.Stretch
            )
            table.setStyleSheet("""
                QTableWidget {
                    background-color: white;
                    alternate-background-color: #f8fafc;
                    gridline-color: #e5e7eb;
                    font-size: 13px;
                }
                QTableWidget::item:hover { background-color: #e2e8f0; }
                QHeaderView::section {
                    background-color: #1e293b;
                    color: white;
                    padding: 6px;
                    border: none;
                    font-weight: bold;
                }
            """)

        self.ui.tableBooks.setColumnCount(7)
        self.ui.tableBooks.setHorizontalHeaderLabels([
            "Tên Sách", "Thể Loại", "Tác Giả",
            "Giá Mua", "Giá Thuê", "Số Lượng", "NXB"
        ])
        style_table(self.ui.tableBooks, 0)
        self.ui.tableBooks.setColumnWidth(1, 120)
        self.ui.tableBooks.setColumnWidth(2, 150)
        self.ui.tableBooks.setColumnWidth(3, 100)
        self.ui.tableBooks.setColumnWidth(4, 100)
        self.ui.tableBooks.setColumnWidth(5, 80)
        self.ui.tableBooks.setColumnWidth(6, 120)

        self.ui.tableSales.setColumnCount(6)
        self.ui.tableSales.setHorizontalHeaderLabels([
            "Tên Sách", "SL", "Tổng Tiền", "Thanh Toán", "Mã KM", "Ngày Mua"
        ])
        style_table(self.ui.tableSales, 0)
        self.ui.tableSales.setColumnWidth(1, 60)
        self.ui.tableSales.setColumnWidth(2, 120)
        self.ui.tableSales.setColumnWidth(3, 120)
        self.ui.tableSales.setColumnWidth(4, 100)
        self.ui.tableSales.setColumnWidth(5, 160)

        self.ui.tableRentals.setColumnCount(7)  # tăng từ 6 lên 7
        self.ui.tableRentals.setHorizontalHeaderLabels([
            "Tên Sách", "Số Lượng", "Số Ngày", "Tiền Thuê", "Ngày Thuê", "Ngày Trả", "Trạng Thái"
        ])
        style_table(self.ui.tableRentals, 0)
        self.ui.tableRentals.setColumnWidth(1, 80)  
        self.ui.tableRentals.setColumnWidth(2, 80)   
        self.ui.tableRentals.setColumnWidth(3, 120)  
        self.ui.tableRentals.setColumnWidth(4, 120) 
        self.ui.tableRentals.setColumnWidth(5, 120)  


    # ==================================================
    # CART BADGE
    # ==================================================

    def update_buy_badge(self):
        self.ui.btnViewBuyCart.setText(f"🛍 Giỏ Mua ({len(self.buy_cart)})")

    def update_rent_badge(self):
        self.ui.btnViewRentCart.setText(f"🛒 Giỏ Thuê ({len(self.rent_cart)})")

    # ==================================================
    # EVENTS
    # ==================================================

    def setup_events(self):

        self.ui.btnSearch.clicked.connect(self.search_books)
        self.ui.txtSearch.textChanged.connect(self.search_books)
        self.ui.cmbCategoryFilter.currentIndexChanged.connect(self.search_books)
        self.ui.btnLoad.clicked.connect(self.reload_all)

        self.ui.btnLoadSales.clicked.connect(self.load_sales_history)  
        self.ui.btnSearchSales.clicked.connect(self.search_sales)   

        self.ui.btnLoadRentals.clicked.connect(self.load_rental_history)
        self.ui.btnSearchRentals.clicked.connect(self.search_rentals)
        self.ui.btnReturn.clicked.connect(self.return_book)
        self.ui.tableRentals.cellDoubleClicked.connect(lambda *_: self.return_book())
        # CART
        self.ui.btnAddToCart.clicked.connect(self.add_to_rent_cart)
        self.ui.btnViewRentCart.clicked.connect(self.open_rent_cart)

        self.ui.btnAddToBuyCart.clicked.connect(self.add_to_buy_cart)
        self.ui.btnViewBuyCart.clicked.connect(self.open_buy_cart)
        # LOGOUT
        self.ui.btnLogout.clicked.connect(self.logout)
        self.ui.btnChangePassword.clicked.connect(self.change_password)
        self.ui.btnChangeUsername.clicked.connect(self.change_username)
        self.ui.btnSettings.clicked.connect(self.open_settings)


    def search_sales(self):
        keyword = self.ui.txtSearchSales.text().strip().lower()
        sales = self.sale_model.get_sales_by_customer(self.user["id"])

        self.ui.tableSales.setRowCount(0)
        for row, sale in enumerate(sales):
            if keyword in sale["title"].lower():
                self.ui.tableSales.insertRow(self.ui.tableSales.rowCount())
                r = self.ui.tableSales.rowCount() - 1
                self.ui.tableSales.setItem(r, 0, QTableWidgetItem(sale["title"]))
                self.ui.tableSales.setItem(r, 1, QTableWidgetItem(str(sale["quantity"])))
                self.ui.tableSales.setItem(r, 2, QTableWidgetItem(str(sale["total"])))
                self.ui.tableSales.setItem(r, 3, QTableWidgetItem(sale["payment_method"] or ""))
                self.ui.tableSales.setItem(r, 4, QTableWidgetItem(sale["promo_code"] or ""))
                self.ui.tableSales.setItem(r, 5, QTableWidgetItem(sale["created_at"]))

    def search_rentals(self):
        keyword = self.ui.txtSearchRentals.text().strip().lower()
        rentals = self.rental_model.get_rentals_by_customer(self.user["id"])

        self.ui.tableRentals.setRowCount(0)
        for row, rental in enumerate(rentals):
            if keyword in rental["title"].lower():
                self.ui.tableRentals.insertRow(self.ui.tableRentals.rowCount())
                r = self.ui.tableRentals.rowCount() - 1
                item = QTableWidgetItem(rental["title"])
                item.setData(1000, rental["rental_id"])
                self.ui.tableRentals.setItem(r, 0, item)
                self.ui.tableRentals.setItem(r, 1, QTableWidgetItem(str(rental.get("quantity", ""))))
                self.ui.tableRentals.setItem(r, 2, QTableWidgetItem(str(rental["return_days"])))
                self.ui.tableRentals.setItem(r, 3, QTableWidgetItem(str(rental["total"])))
                self.ui.tableRentals.setItem(r, 4, QTableWidgetItem(rental["rent_date"]))
                self.ui.tableRentals.setItem(r, 5, QTableWidgetItem(rental["return_date"] or ""))
                self.ui.tableRentals.setItem(r, 6, QTableWidgetItem(rental["status"]))
    # ==================================================
    # BUY CART
    # ==================================================

    def add_to_buy_cart(self):

        row = self.ui.tableBooks.currentRow()
        if row < 0:
            self.show_error("Vui lòng chọn sách!")
            return

        quantity = self.ui.spinQuantity.value()
        if quantity <= 0:
            self.show_error("Số lượng phải lớn hơn 0!")
            return

        item = self.ui.tableBooks.item(row, 0)
        book_id = item.data(1000)
        title = item.text()
        price = float(self.ui.tableBooks.item(row, 3).text())

        self.buy_cart = self.cart_model.get_cart(self.user["id"], "BUY")

        for c in self.buy_cart:
            if int(c["book_id"]) == int(book_id):

                self.cart_model.update_quantity(
                    self.user["id"],
                    book_id,
                    "BUY",
                    quantity
                )

                self.buy_cart = self.cart_model.get_cart(self.user["id"], "BUY")
                self.update_buy_badge()
                self.show_info("Đã cập nhật số lượng trong giỏ mua!")
                return

        self.cart_model.add_item(
            self.user["id"],
            {
                "book_id": book_id,
                "title": title,
                "quantity": quantity,
                "price": price
            },
            "BUY"
        )

        self.buy_cart = self.cart_model.get_cart(self.user["id"], "BUY")
        self.update_buy_badge()

        self.show_info("Đã thêm vào giỏ mua!")

        

    def open_buy_cart(self):

        self.buy_cart = self.cart_model.get_cart(self.user["id"], "BUY")
        
        cart_copy = [dict(i) for i in self.buy_cart]

        dialog = BuyCartDialog(
            self.window,
            cart_copy,
            on_checkout=self.do_checkout_buy,
            on_validate_promo=self.validate_promo
        )

        dialog.exec()

        if dialog.confirmed:
            self.cart_model.clear_cart(self.user["id"], "BUY")
            self.buy_cart = self.cart_model.get_cart(self.user["id"], "BUY")
            self.update_buy_badge()
            self.reload_all()
        else:
            self.buy_cart = self.cart_model.get_cart(self.user["id"], "BUY")
            self.update_buy_badge()


    # ================= VALIDATE PROMO =================
    def validate_promo(self, code, subtotal):

        ok, msg, discount = self.promo_model.validate_promo(code, subtotal)

        if not ok:
            return False, msg, 0

        return True, msg, discount


    # ================= CHECKOUT BUY =================
    def do_checkout_buy(self, cart, payment_method, promo_code, discount_amount):

        items = [(item["book_id"], item["quantity"]) for item in cart]

        ok, msg = self.sale_model.create_sale(
            self.user["id"],
            items,
            payment_method,
            promo_code,
            discount_amount
        )

        if ok:
            if promo_code:
                self.promo_model.increase_used_count(promo_code)

            # QUAN TRỌNG
            cart.clear()

            self.reload_all()

        return ok, msg

    # ==================================================
    # RENT CART
    # ==================================================

    def add_to_rent_cart(self):

        row = self.ui.tableBooks.currentRow()
        if row < 0:
            self.show_error("Vui lòng chọn sách!")
            return

        quantity = self.ui.spinQuantity.value()
        rent_days = self.ui.spinRentDays.value()

        if quantity <= 0 or rent_days <= 0:
            self.show_error("Số lượng và số ngày thuê phải lớn hơn 0!")
            return

        item = self.ui.tableBooks.item(row, 0)
        book_id = item.data(1000)
        title = item.text()
        price = float(self.ui.tableBooks.item(row, 4).text())

        for c in self.rent_cart:
            if int(c["book_id"]) == int(book_id):
                # increment both quantity and rent_days for existing rent item
                self.cart_model.update_quantity(
                    self.user["id"], book_id, "RENT", quantity, rent_days
                )
                self.rent_cart = self.cart_model.get_cart(self.user["id"], "RENT")
                self.update_rent_badge()
                self.show_info("Đã cập nhật giỏ thuê!")
                return

        self.cart_model.add_item(
            self.user["id"],
            {
                "book_id": book_id,
                "title": title,
                "quantity": quantity,
                "price": price,
                "rent_days": rent_days
            },
            "RENT"
        )

        self.rent_cart = self.cart_model.get_cart(self.user["id"], "RENT")
        self.update_rent_badge()

        self.show_info("Đã thêm vào giỏ thuê!")

    def open_rent_cart(self):

        
        self.rent_cart = self.cart_model.get_cart(self.user["id"], "RENT")

        def do_checkout(cart):
            book_list = [(i["book_id"], i["quantity"]) for i in cart]
            rent_days = cart[0]["rent_days"]
            return self.rental_model.create_rental(
                self.user["id"],
                book_list,
                rent_days
            )

        dialog = RentCartDialog(self.window, self.rent_cart, on_checkout=do_checkout)
        dialog.exec()

        if dialog.confirmed:
            self.cart_model.clear_cart(self.user["id"], "RENT")
            self.rent_cart = self.cart_model.get_cart(self.user["id"], "RENT")
            self.update_rent_badge()
            self.reload_all()
        else:
            # ✅ Sync lại sau khi đóng dialog
            self.rent_cart = self.cart_model.get_cart(self.user["id"], "RENT")
            self.update_rent_badge()


    # ==================================================
    # BOOK FUNCTIONS (giữ nguyên logic cũ)
    # ==================================================

    def search_books(self):
        keyword = self.ui.txtSearch.text().strip()
        category = self.ui.cmbCategoryFilter.currentText() if self.ui.cmbCategoryFilter.currentIndex() >= 0 else "Tất cả"
        self.load_books(keyword, category)

    def load_books(self, keyword="", category="Tất cả"):
        if category and category != "Tất cả":
            books = self.book_model.get_books_by_category(category)
            if keyword:
                books = [book for book in books if keyword.lower() in book["title"].lower() or keyword.lower() in book["author"].lower()]
        else:
            books = self.book_model.search_books(keyword) if keyword else self.book_model.get_all_books()

        self.ui.tableBooks.setRowCount(0)

        for row, book in enumerate(books):
            self.ui.tableBooks.insertRow(row)

            item = QTableWidgetItem(book["title"])
            item.setData(1000, book["id"])
            item.setToolTip(f"{book['title']}\n{book['author']}\n{book['publisher']}")

            self.ui.tableBooks.setItem(row, 0, item)
            self.ui.tableBooks.setItem(row, 1, QTableWidgetItem(book["category"]))
            self.ui.tableBooks.setItem(row, 2, QTableWidgetItem(book["author"]))
            self.ui.tableBooks.setItem(row, 3, QTableWidgetItem(str(book["price"])))
            self.ui.tableBooks.setItem(row, 4, QTableWidgetItem(str(book["rental_price"])))
            self.ui.tableBooks.setItem(row, 5, QTableWidgetItem(str(book["quantity"])))
            self.ui.tableBooks.setItem(row, 6, QTableWidgetItem(book["publisher"]))

    # ==================================================
    # BUY / RENT LẺ
    # ==================================================

    def load_categories(self):
        categories = self.category_model.get_all_categories()
        self.ui.cmbCategoryFilter.blockSignals(True)
        self.ui.cmbCategoryFilter.clear()
        self.ui.cmbCategoryFilter.addItem("Tất cả")
        for category in categories:
            self.ui.cmbCategoryFilter.addItem(category["name"])
        self.ui.cmbCategoryFilter.blockSignals(False)


    def _get_selected(self):
        row = self.ui.tableBooks.currentRow()
        if row < 0:
            return None, None

        qty = self.ui.spinQuantity.value()
        if qty <= 0:
            return None, None

        item = self.ui.tableBooks.item(row, 0)
        book_id = item.data(1000)
        price = float(self.ui.tableBooks.item(row, 3).text())

        return book_id, qty * price

    def buy_book_qr(self):
        book_id, total = self._get_selected()
        if book_id is None:
            return

        qty = self.ui.spinQuantity.value()

        dialog = QRPaymentDialog(self.window, f"{self.user['id']}{book_id}{qty}", total)
        result = dialog.exec()

        if result and dialog.paid:
            self.sale_model.create_sale(
                self.user["id"], [(book_id, qty)],
                payment_method="QR"
            )

            self.reload_all()

    def buy_book_vnpay(self):
        book_id, total = self._get_selected()
        if book_id is None:
            return

        qty = self.ui.spinQuantity.value()

        dialog = BankTransferDialog(self.window, f"{self.user['id']}{book_id}{qty}", total)
        result = dialog.exec()

        if result and dialog.paid:
            self.sale_model.create_sale(
                self.user["id"], [(book_id, qty)],
                payment_method="VNPAY"
            )

            self.reload_all()

    def rent_book(self):
        row = self.ui.tableBooks.currentRow()
        if row < 0:
            return

        qty = self.ui.spinQuantity.value()
        days = self.ui.spinRentDays.value()

        item = self.ui.tableBooks.item(row, 0)
        book_id = item.data(1000)

        self.rental_model.create_rental(
            self.user["id"],
            [(book_id, qty)],
            days
        )

        self.reload_all()



    def load_sales_history(self):

        sales = self.sale_model.get_sales_by_customer(self.user["id"])

        self.ui.tableSales.setRowCount(0)

        for row, sale in enumerate(sales):
            self.ui.tableSales.insertRow(row)

            self.ui.tableSales.setItem(row, 0, QTableWidgetItem(sale["title"]))
            self.ui.tableSales.setItem(row, 1, QTableWidgetItem(str(sale["quantity"])))
            self.ui.tableSales.setItem(row, 2, QTableWidgetItem(str(sale["total"])))
            self.ui.tableSales.setItem(row, 3, QTableWidgetItem(sale["payment_method"] or ""))
            self.ui.tableSales.setItem(row, 4, QTableWidgetItem(sale["promo_code"] or ""))
            self.ui.tableSales.setItem(row, 5, QTableWidgetItem(sale["created_at"]))



    def load_rental_history(self):
        rentals = self.rental_model.get_rentals_by_customer(self.user["id"])
        self.ui.tableRentals.setRowCount(0)

        for row, rental in enumerate(rentals):
            self.ui.tableRentals.insertRow(row)

            item = QTableWidgetItem(rental.get("book_title", ""))
            item.setData(1000, rental["rental_id"])
            item.setToolTip(f"{rental.get('book_title', '')}\nNgày thuê: {rental.get('rent_date', '')}\nNgày trả: {rental.get('return_date') or 'Chưa trả'}\nTrạng thái: {rental.get('status', '')}")

            self.ui.tableRentals.setItem(row, 0, item)
            self.ui.tableRentals.setItem(row, 1, QTableWidgetItem(str(rental.get("quantity", ""))))
            self.ui.tableRentals.setItem(row, 2, QTableWidgetItem(str(rental.get("return_days", ""))))
            self.ui.tableRentals.setItem(row, 3, QTableWidgetItem(str(rental.get("total", ""))))
            self.ui.tableRentals.setItem(row, 4, QTableWidgetItem(rental.get("rent_date", "")))
            self.ui.tableRentals.setItem(row, 5, QTableWidgetItem(rental.get("return_date") or ""))
            self.ui.tableRentals.setItem(row, 6, QTableWidgetItem(rental.get("status", "")))

            # 👇 Tô màu theo trạng thái
            if rental["status"] == "Quá hạn":
                color = QtGui.QColor("#fee2e2")   # đỏ nhạt
            elif rental["status"] == "Đã trả":
                color = QtGui.QColor("#dcfce7")   # xanh lá nhạt
            else:
                color = None

            if color:
                for col in range(self.ui.tableRentals.columnCount()):
                    self.ui.tableRentals.item(row, col).setBackground(color)

    # ==================================================
    # RETURN
    # ==================================================

    def return_book(self):
        selected_row = self.ui.tableRentals.currentRow()

        if selected_row < 0:
            self.show_error("Vui lòng chọn sách cần trả")
            return

        item = self.ui.tableRentals.item(selected_row, 0)
        rental_id = item.data(1000)

        if not rental_id:
            self.show_error("Không tìm thấy mã thuê")
            return

        # 👇 Kiểm tra quá hạn trước khi trả
        status = self.ui.tableRentals.item(selected_row, 6).text()
        
        if status == "Quá hạn":
            return_date_str = self.ui.tableRentals.item(selected_row, 5).text()
            from datetime import datetime
            return_date = datetime.strptime(return_date_str, "%Y-%m-%d").date()
            today = datetime.now().date()
            late_days = (today - return_date).days
            fine = late_days * 5000  # 5000đ/ngày

            reply = QMessageBox.question(
                self.window,
                "Quá Hạn - Tiền Phạt",
                f"⚠️ Sách quá hạn {late_days} ngày!\n"
                f"💰 Tiền phạt: {fine:,}đ\n\n"
                f"Xác nhận trả sách và nộp phạt?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )

            if reply == QMessageBox.StandardButton.No:
                return

        success = self.rental_model.return_book(rental_id)

        if success:
            if status == "Quá hạn":
                self.show_info(f"Trả sách thành công!\n💰 Đã thu phạt: {fine:,}đ")
            else:
                self.show_info("Trả sách thành công!")
            self.load_rental_history()
        else:
            self.show_error("Không thể trả sách (có thể đã trả rồi)")

    def change_password(self):
        old_password, ok = QInputDialog.getText(
            self.window,
            "Đổi mật khẩu",
            "Mật khẩu hiện tại:",
            QLineEdit.EchoMode.Password
        )
        if not ok or not old_password.strip():
            return

        new_password, ok = QInputDialog.getText(
            self.window,
            "Đổi mật khẩu",
            "Mật khẩu mới:",
            QLineEdit.EchoMode.Password
        )
        if not ok or not new_password.strip():
            return

        confirm_password, ok = QInputDialog.getText(
            self.window,
            "Đổi mật khẩu",
            "Xác nhận mật khẩu mới:",
            QLineEdit.EchoMode.Password
        )
        if not ok or new_password != confirm_password:
            self.show_error("Xác nhận mật khẩu không khớp.")
            return

        if len(new_password) < 8:
            self.show_error("Mật khẩu mới phải có ít nhất 8 ký tự.")
            return

        cursor = self.db.conn.cursor()
        cursor.execute("SELECT password FROM users WHERE id=?", (self.user["id"],))
        row = cursor.fetchone()

        if row is None:
            self.show_error("Không tìm thấy tài khoản.")
            return

        if row["password"] != self.db.hash_password(old_password):
            self.show_error("Mật khẩu hiện tại không đúng.")
            return

        self.db.execute(
            "UPDATE users SET password=? WHERE id=?",
            (self.db.hash_password(new_password), self.user["id"])
        )
        self.show_info("Đổi mật khẩu thành công.")

    def change_username(self):
        new_username, ok = QInputDialog.getText(
            self.window,
            "Đổi tài khoản",
            "Tên đăng nhập mới:",
            QLineEdit.EchoMode.Normal,
            self.user.get("username", "")
        )
        if not ok or not new_username.strip():
            return

        new_username = new_username.strip()
        if new_username == self.user.get("username"):
            self.show_info("Tên đăng nhập chưa thay đổi.")
            return

        cursor = self.db.conn.cursor()
        cursor.execute(
            "SELECT id FROM users WHERE username=? AND id<>?",
            (new_username, self.user["id"])
        )
        if cursor.fetchone():
            self.show_error("Tên đăng nhập đã tồn tại.")
            return

        self.db.execute(
            "UPDATE users SET username=? WHERE id=?",
            (new_username, self.user["id"])
        )
        self.user["username"] = new_username
        self.show_info("Đã đổi tên đăng nhập.")
        self.load_profile()

    def open_settings(self):
        from dialogs.settings_dialog import SettingsDialog

        dialog = SettingsDialog(self.window, self.db, self.user["id"])
        res = dialog.exec()
        if res:
            # reload profile after settings saved
            self.load_profile()

    # ==================================================
    # PROFILE + RELOAD
    # ==================================================

    def load_profile(self):
        cursor = self.db.conn.cursor()
        cursor.execute(
            "SELECT fullname, username, email, phone, address FROM users WHERE id=?",
            (self.user["id"],)
        )
        row = cursor.fetchone()
        if not row:
            return

        row_data = dict(row)
        self.user.update(row_data)
        self.ui.lblName.setText(f"Họ tên: {row_data['fullname'] or ''}")
        self.ui.lblUsername.setText(f"Tên đăng nhập: {row_data['username'] or ''}")
        self.ui.lblEmail.setText(f"Email: {row_data['email'] or ''}")
        self.ui.lblPhone.setText(f"SĐT: {row_data['phone'] or ''}")
        self.ui.lblAddress.setText(f"Địa chỉ: {row_data['address'] or ''}")

        total_spent = self.get_total_spent()
        self.ui.lblTotalSpent.setText(f"Tổng chi tiêu: {total_spent:,} đ")

    def get_total_spent(self):
        sales = self.sale_model.get_sales_by_customer(self.user["id"])
        rentals = self.rental_model.get_rentals_by_customer(self.user["id"])
        total = 0

        def _to_int_total(row):
            # row may be a dict or sqlite3.Row (which supports indexing by key)
            try:
                val = row["total"]
            except Exception:
                try:
                    val = row.get("total", 0)
                except Exception:
                    val = 0
            try:
                return int(val or 0)
            except Exception:
                return 0

        for s in sales:
            total += _to_int_total(s)
        for r in rentals:
            total += _to_int_total(r)

        return total

    def reload_all(self):

        self.buy_cart = self.cart_model.get_cart(self.user["id"], "BUY")
        self.rent_cart = self.cart_model.get_cart(self.user["id"], "RENT")
        self.load_categories()
        self.ui.cmbCategoryFilter.setCurrentIndex(0)
        self.load_books()
        self.ui.txtSearchSales.clear()      
        self.ui.txtSearchRentals.clear() 
        self.load_sales_history()
        self.load_rental_history()
        self.load_profile()
        self.update_buy_badge()
        self.update_rent_badge()

    # ==================================================
    # LOGOUT
    # ==================================================

    def logout(self):
        self.window.close()
        self.login_window.show()