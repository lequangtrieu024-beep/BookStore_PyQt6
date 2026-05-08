# controllers/customer_controller.py

from datetime import datetime, timedelta
from dialogs.payment_dialog import BankTransferDialog, QRPaymentDialog
from PyQt6 import QtGui
from models.promotion_model import PromotionModel
from PyQt6.QtWidgets import (
    QMessageBox,
    QTableWidgetItem,
    QHeaderView
)

from models.book_model import BookModel
from models.sale_model import SaleModel
from models.rental_model import RentalModel


class CustomerController:

    def __init__(self, window, user, login_window):

        self.window = window
        self.ui = window.ui

        self.user = user
        self.login_window = login_window

        # ================= DATABASE =================
        self.db = window.db

        # ================= MODELS =================
        self.book_model = BookModel(self.db)
        self.sale_model = SaleModel(self.db)
        self.rental_model = RentalModel(self.db)
        self.promo_model = PromotionModel(self.db)
        self.setup_tables()
        self.setup_events()

        self.reload_all()
        self.load_profile()
        self.current_discount = 0
        self.current_promo_code = None

    # def show_chart(self):

    #     sales = self.sale_model.get_sales_by_customer(self.user["id"])
    #     rentals = self.rental_model.get_rentals_by_customer(self.user["id"])

    #     buy_total = sum(s["price"] * s["quantity"] for s in sales)
    #     rent_total = sum(r["total"] for r in rentals)

    #     labels = ["Mua", "Thuê"]
    #     values = [buy_total, rent_total]

    #     plt.bar(labels, values)
    #     plt.title("Thống kê chi tiêu cá nhân")
    #     plt.ylabel("VND")
    #     plt.show()


    def update_total_spent(self):

        sales = self.sale_model.get_sales_by_customer(self.user["id"])

        buy_total = sum(s["total"] for s in sales)

        self.ui.lblTotalSpent.setText(f"{buy_total:,.0f} đ")



    def calculate_fine(self, rent_date, allowed_days):

        if isinstance(rent_date, str):
            rent_date = datetime.strptime(rent_date, "%Y-%m-%d")

        due = rent_date + timedelta(days=allowed_days)
        today = datetime.now()

        if today > due:
            days_late = (today - due).days
            return days_late * 5000

        return 0

    # ==================================================
    # SETUP TABLES
    # ==================================================

    def setup_tables(self):

        self.ui.tableSales.setColumnCount(6)   

        self.ui.tableSales.setHorizontalHeaderLabels([
            "Tên Truyện",
            "Số Lượng",
            "Tổng Tiền",
            "Thanh Toán",
            "Mã Giảm Giá",
            "Ngày Mua"
        ])

        self.ui.tableSales.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.ui.tableRentals.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.ui.tableBooks.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

    # ==================================================
    # EVENTS
    # ==================================================

    def setup_events(self):

        self.ui.btnSearch.clicked.connect(
            self.search_books
        )

        self.ui.btnBuyQR.clicked.connect(
            self.buy_book_qr
        )

        self.ui.btnBuyVNPay.clicked.connect(
            self.buy_book_vnpay
        )

        self.ui.btnRent.clicked.connect(
            self.rent_book
        )

        self.ui.btnReturn.clicked.connect(
            self.return_book
        )

        self.ui.btnSearchSales.clicked.connect(
            self.search_sales
        )

        self.ui.btnSearchRentals.clicked.connect(
            self.search_rentals
        )

        self.ui.btnLoadSales.clicked.connect(
            self.load_sales
        )

        self.ui.btnLoadRentals.clicked.connect(
            self.load_rentals
        )

        self.ui.btnLogout.clicked.connect(
            self.logout
        )  
        self.ui.btnApplyPromo.clicked.connect(
            self.apply_promo
        )

    def apply_promo(self):

            code = self.ui.txtPromo.text().strip().upper()

            if not code:
                QMessageBox.warning(self.window, "Lỗi", "Nhập mã giảm giá")
                return

            book_id, total = self._get_selected_book_and_quantity()

            if book_id is None:
                return

            ok, msg, discount_money = self.promo_model.validate_promo(code, total)

            if not ok:
                QMessageBox.warning(self.window, "Lỗi", msg)
                return

            final_total = total - discount_money

            QMessageBox.information(
                self.window,
                "Thành công",
                f"{msg}\nGiảm: {discount_money:,.0f} đ\nCòn lại: {final_total:,.0f} đ"
            )

            self.current_discount = discount_money
            self.current_promo_code = code
    # ==================================================
    # LOAD BOOKS
    # ==================================================

    def load_books(self, keyword=""):

        if keyword:
            books = self.book_model.search_books(keyword)
        else:
            books = self.book_model.get_all_books()

        self.ui.tableBooks.setRowCount(0)

        for row, book in enumerate(books):

            self.ui.tableBooks.insertRow(row)

            item_title = QTableWidgetItem(book["title"])
            item_title.setData(1000, book["id"])

            self.ui.tableBooks.setItem(row, 0, item_title)
            self.ui.tableBooks.setItem(row, 1, QTableWidgetItem(book["category"]))
            self.ui.tableBooks.setItem(row, 2, QTableWidgetItem(book["author"]))
            self.ui.tableBooks.setItem(row, 3, QTableWidgetItem(str(book["price"])))
            self.ui.tableBooks.setItem(row, 4, QTableWidgetItem(str(book["rental_price"])))
            self.ui.tableBooks.setItem(row, 5, QTableWidgetItem(str(book["quantity"])))
            self.ui.tableBooks.setItem(row, 6, QTableWidgetItem(book["publisher"]))

    def search_books(self):

        keyword = self.ui.txtSearch.text().strip()

        self.load_books(keyword)

    # ==================================================
    # BUY BOOK
    # ==================================================

    # Thêm 2 method mới, thay thế buy_book cũ

    def buy_book(self):
        """Gọi chung, hiện dialog chọn - nhưng ở đây ta tách 2 nút riêng"""
        pass

    def _get_selected_book_and_quantity(self):
        """Helper lấy thông tin sách đang chọn"""
        row = self.ui.tableBooks.currentRow()

        if row < 0:
            QMessageBox.warning(self.window, "Lỗi", "Vui lòng chọn sách!")
            return None, None

        quantity = self.ui.spinQuantity.value()

        if quantity <= 0:
            QMessageBox.warning(self.window, "Lỗi", "Số lượng phải lớn hơn 0!")
            return None, None

        item = self.ui.tableBooks.item(row, 0)
        book_id = item.data(1000)
        price = float(self.ui.tableBooks.item(row, 3).text())
        total = int(price * quantity)

        return book_id, total

    def buy_book_qr(self):

        book_id, total = self._get_selected_book_and_quantity()
        if book_id is None:
            return

        quantity = self.ui.spinQuantity.value()
        order_id = f"{self.user['id']}{book_id}{quantity}"

        dialog = QRPaymentDialog(self.window, order_id, total)
        result = dialog.exec()

        if result and dialog.paid:

            ok, msg = self.sale_model.create_sale(
                self.user["id"],
                [(book_id, quantity)],
                payment_method="QR",
                promo_code=self.current_promo_code,
                discount_amount=self.current_discount
            )

            QMessageBox.information(self.window, "Thông báo", msg)

            if ok:

                # 👉 Tăng số lần dùng mã (PHẢI đặt trước khi reset)
                if self.current_promo_code:
                    self.promo_model.increase_used_count(self.current_promo_code)

                # 👉 Reset sau khi dùng xong
                self.current_discount = 0
                self.current_promo_code = None

                self.reload_all()

        else:
            QMessageBox.information(self.window, "Thông báo", "Đã hủy thanh toán.")
 

    def buy_book_vnpay(self):

        book_id, total = self._get_selected_book_and_quantity()
        if book_id is None:
            return

        quantity = self.ui.spinQuantity.value()
        order_id = f"{self.user['id']}{book_id}{quantity}"

        dialog = BankTransferDialog(self.window, order_id, total)
        result = dialog.exec()

        if result and dialog.paid:

            ok, msg = self.sale_model.create_sale(
                self.user["id"],
                [(book_id, quantity)],
                payment_method="VNPAY",
                promo_code=self.current_promo_code,
                discount_amount=self.current_discount
            )

            QMessageBox.information(self.window, "Thông báo", msg)

            if ok:

                if self.current_promo_code:
                    self.promo_model.increase_used_count(self.current_promo_code)

                self.current_discount = 0
                self.current_promo_code = None

                self.reload_all()

        else:
            QMessageBox.information(self.window, "Thông báo", "Đã hủy thanh toán.")

    # ==================================================
    # RENT BOOK
    # ==================================================

    def rent_book(self):

        row = self.ui.tableBooks.currentRow()

        if row < 0:
            QMessageBox.warning(self.window, "Lỗi", "Vui lòng chọn sách!")
            return

        quantity = self.ui.spinQuantity.value()

        if quantity <= 0:
            QMessageBox.warning(self.window, "Lỗi", "Số lượng phải lớn hơn 0!")
            return

        rent_days = self.ui.spinRentDays.value()

        if rent_days <= 0:
            QMessageBox.warning(self.window, "Lỗi", "Số ngày thuê phải lớn hơn 0!")
            return

        item = self.ui.tableBooks.item(row, 0)
        book_id = item.data(1000)

        ok, msg = self.rental_model.create_rental(
            self.user["id"],
            [(book_id, quantity)],
            rent_days
        )

        QMessageBox.information(self.window, "Thông báo", msg)

        if ok:
            self.reload_all()

    # ==================================================
    # RETURN BOOK
    # ==================================================

    def return_book(self):

        row = self.ui.tableRentals.currentRow()

        if row < 0:
            QMessageBox.warning(self.window, "Lỗi", "Chọn đơn thuê!")
            return

        item = self.ui.tableRentals.item(row, 0)
        rental_id = item.data(1000)

        ok, data = self.rental_model.return_rental_with_fine(rental_id)

        if ok:

            fine = data["fine"]

            QMessageBox.information(
                self.window,
                "Trả sách",
                f"Trả thành công\nPhí trễ: {fine:,} VND"
            )

            self.reload_all()
            self.update_total_spent()

    # ==================================================
    # SALES
    # ==================================================

    def load_sales(self):

        data = self.sale_model.get_sales_by_customer(
            self.user["id"]
        )

        self.render_sales(data)

    def search_sales(self):

        keyword = self.ui.txtSearchSales.text().strip().lower()

        data = self.sale_model.get_sales_by_customer(
            self.user["id"]
        )

        if keyword:

            data = [
                item for item in data
                if keyword in item["title"].lower()
            ]

        self.render_sales(data)

    def render_sales(self, data):

        self.ui.tableSales.setRowCount(0)

        for row, item in enumerate(data):

            self.ui.tableSales.insertRow(row)

            # 0 - Tên sách
            self.ui.tableSales.setItem(
                row, 0,
                QTableWidgetItem(item["title"])
            )

            # 1 - Số lượng
            self.ui.tableSales.setItem(
                row, 1,
                QTableWidgetItem(str(item["quantity"]))
            )

            # 2 - Tổng tiền
            self.ui.tableSales.setItem(
                row, 2,
                QTableWidgetItem(f"{item['total']:,} đ")
            )

            # 3 - Thanh toán
            self.ui.tableSales.setItem(
                row, 3,
                QTableWidgetItem(item["payment_method"])
            )

            # 4 - Mã giảm giá
            promo = item["promo_code"] if item["promo_code"] else "None"

            self.ui.tableSales.setItem(
                row, 4,
                QTableWidgetItem(promo)
            )

            # 5 - Ngày mua (có giờ)
            self.ui.tableSales.setItem(
                row, 5,
                QTableWidgetItem(str(item["created_at"]))
            )

    # ==================================================
    # RENTALS
    # ==================================================

    def load_rentals(self):

        data = self.rental_model.get_rentals_by_customer(
            self.user["id"]
        )

        self.render_rentals(data)

    def search_rentals(self):

        keyword = self.ui.txtSearchRentals.text().strip().lower()

        data = self.rental_model.get_rentals_by_customer(
            self.user["id"]
        )

        if keyword:

            data = [
                item for item in data
                if keyword in item["title"].lower()
                or keyword in item["status"].lower()
            ]

        self.render_rentals(data)

    def render_rentals(self, data):

        self.ui.tableRentals.setRowCount(0)

        for row, item in enumerate(data):

            self.ui.tableRentals.insertRow(row)

            title = item["title"] if "title" in item.keys() else f"Rental #{item['rental_id']}"

            title_item = QTableWidgetItem(title)
            title_item.setData(1000, item["rental_id"])

            status = item["status"]

            if status == "Quá hạn":
                title_item.setBackground(QtGui.QColor("red"))
                title_item.setForeground(QtGui.QColor("white"))

            elif status == "Đã trả":
                title_item.setBackground(QtGui.QColor("green"))
                title_item.setForeground(QtGui.QColor("white"))

            # Tính số ngày từ rent_date đến return_date
            try:
                rent_date = datetime.strptime(str(item["rent_date"]), "%Y-%m-%d")
                return_date = datetime.strptime(str(item["return_date"]), "%Y-%m-%d")
                num_days = (return_date - rent_date).days 
            except:
                num_days = item.get("quantity", 0)

            self.ui.tableRentals.setItem(row, 0, title_item)
            self.ui.tableRentals.setItem(row, 1, QTableWidgetItem(str(num_days)))        # Số Ngày
            self.ui.tableRentals.setItem(row, 2, QTableWidgetItem(str(item["total"])))   # Tiền Thuê
            self.ui.tableRentals.setItem(row, 3, QTableWidgetItem(str(item["rent_date"])))   # Ngày Thuê
            self.ui.tableRentals.setItem(row, 4, QTableWidgetItem(str(item["return_date"]))) # Ngày Trả
            self.ui.tableRentals.setItem(row, 5, QTableWidgetItem(status))               # Trạng Thái

    # ==================================================
    # PROFILE
    # ==================================================

    def load_profile(self):

        self.ui.lblName.setText(
            self.user["fullname"]
        )

        self.ui.lblUsername.setText(
            self.user["username"]
        )

        self.ui.lblEmail.setText(
            self.user["email"]
        )

    # ==================================================
    # RELOAD
    # ==================================================

    def reload_all(self):

        self.ui.txtSearch.clear()

        self.ui.spinQuantity.setValue(1)

        self.load_books()
        self.load_sales()
        self.load_rentals()
        self.update_total_spent() 

    # ==================================================
    # LOGOUT
    # ==================================================

    def logout(self):

        self.login_window.show()

        self.window.close()