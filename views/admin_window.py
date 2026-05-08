from PyQt6.QtWidgets import (
    QMainWindow,
    QMessageBox,
    QTableWidgetItem,
    QHeaderView
)

from ui.ui_admin import Ui_MainWindow
from views.history_window import HistoryWindow
from models.database import Database
from controllers.admin_controller import AdminController


class AdminWindow(QMainWindow):

    def __init__(self, user, login_window):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.user = user
        self.login_window = login_window

        self.db = Database()

        self.controller = AdminController(self)

        
        # ================= CUSTOMER =================
        self.ui.btnSearchCustomer.clicked.connect(self.search_customer)
        self.ui.btnDeleteCustomer.clicked.connect(self.delete_customer)
        self.ui.btnUpdateCustomer.clicked.connect(self.update_customer)
        self.ui.btnLoadDetail.clicked.connect(self.load_selected_book)
        self.ui.tableBooks.cellClicked.connect(self.load_selected_book)
        self.ui.btnLoadDetail.clicked.connect(self.clear_form)
        self.ui.btnViewHistory.clicked.connect(self.open_history)
        self.ui.tableCustomers.cellClicked.connect(self.load_selected_book)
        self.ui.btnViewLoad.clicked.connect(self.clear_form)


        self.ui.tableCustomers.setColumnCount(5)
        self.ui.tableCustomers.setHorizontalHeaderLabels([
            "Họ tên",
            "SĐT",
            "Email",
            "Vai trò",
            "Trạng thái"
        ])

        self.ui.tableCustomers.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.load_customers()

                # ================= TITLE =================
        self.setWindowTitle("Quản lý sách")

        # ================= PLACEHOLDER =================
        self.ui.txtBookName.setPlaceholderText(
            "Nhập tên sách..."
        )

        self.ui.txtCategory.setPlaceholderText(
            "Nhập thể loại..."
        )

        self.ui.txtAuthor.setPlaceholderText(
            "Nhập tác giả..."
        )

        self.ui.txtPublisher.setPlaceholderText(
            "Nhập nhà xuất bản..."
        )

        self.ui.txtSearchBook.setPlaceholderText(
            "Tìm theo tên sách..."
        )

        # ================= TABLE =================
        self.ui.tableBooks.setColumnCount(7)

        self.ui.tableBooks.setHorizontalHeaderLabels([
            "Tên sách",
            "Thể loại",
            "Tác giả",
            "NXB",
            "Giá bán",
            "Giá thuê",
            "Tồn kho"
        ])

        self.ui.tableBooks.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        # ================= LOAD =================
        self.load_books()

        # ================= CONNECT =================
        self.ui.btnAddBook.clicked.connect(
            self.add_book
        )

        self.ui.btnDeleteBook.clicked.connect(
            self.delete_book
        )

        self.ui.btnUpdateBook.clicked.connect(
            self.update_book
        )

        self.ui.btnSearchBook.clicked.connect(
            self.search_book
        )

        self.ui.btnLogout.clicked.connect(
            self.logout
        )

        self.ui.tableBooks.cellClicked.connect(
            self.load_selected_book
        )


    def open_history(self):
        row = self.ui.tableCustomers.currentRow()

        if row < 0:
            return

        user_id = self.ui.tableCustomers.item(row, 0).data(1000)
        user = {"id": user_id}

        self.history = HistoryWindow(user)
        self.history.show()


    def load_customers(self, keyword=""):

        customers = self.db.get_customers(keyword)

        self.ui.tableCustomers.setRowCount(0)

        for row, c in enumerate(customers):

            self.ui.tableCustomers.insertRow(row)

            item = QTableWidgetItem(c["username"])
            item.setData(1000, c["id"])

            self.ui.tableCustomers.setItem(row, 0, item)
            self.ui.tableCustomers.setItem(row, 1, QTableWidgetItem(c["phone"]))
            self.ui.tableCustomers.setItem(row, 2, QTableWidgetItem(c["email"]))

            # role
            self.ui.tableCustomers.setItem(row, 3, QTableWidgetItem(c["role"]))

            # status
            status = "Hoạt động" if c["is_locked"] == 0 else "Khóa"
            self.ui.tableCustomers.setItem(row, 4, QTableWidgetItem(status))

    def search_customer(self):
        keyword = self.ui.txtSearchCustomer.text().strip().lower()
        self.load_customers(keyword)

    def delete_customer(self):

        row = self.ui.tableCustomers.currentRow()

        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Chọn khách hàng")
            return

        customer_id = self.ui.tableCustomers.item(row, 0).data(1000)

        reply = QMessageBox.question(
            self,
            "Xác nhận",
            "Xóa khách hàng này?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:

            ok, msg = self.db.delete_customer(customer_id)

            QMessageBox.information(self, "Thông báo", msg)

            if ok:
                self.load_customers()

    def update_customer(self):

        row = self.ui.tableCustomers.currentRow()

        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Chọn khách hàng")
            return

        customer_id = self.ui.tableCustomers.item(row, 0).data(1000)

        # lấy trạng thái hiện tại
        current_status = self.ui.tableCustomers.item(row, 4).text()

        # 🔥 TOGGLE
        is_locked = 0 if current_status == "Khóa" else 1

        # lấy lại data cũ từ table
        fullname = self.ui.tableCustomers.item(row, 0).text()
        phone = self.ui.tableCustomers.item(row, 1).text()
        email = self.ui.tableCustomers.item(row, 2).text()

        ok, msg = self.db.update_customer(
            customer_id,
            fullname,
            phone,
            email,
            is_locked
        )

        QMessageBox.information(self, "Thông báo", msg)

        if ok:
            self.load_customers()

    def view_history(self):

        row = self.ui.tableCustomers.currentRow()

        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Chọn khách hàng")
            return

        customer_id = self.ui.tableCustomers.item(row, 0).data(1000)

        sales = self.db.get_sales_by_customer(customer_id)
        rentals = self.db.get_rentals_by_customer(customer_id)

        msg = "=== LỊCH SỬ MUA ===\n"

        for s in sales:
            msg += f"{s['title']} - SL: {s['quantity']}\n"

        msg += "\n=== LỊCH SỬ THUÊ ===\n"

        for r in rentals:
            msg += f"{r['title']} - {r['status']}\n"

        QMessageBox.information(self, "History khách hàng", msg)
    # =====================================================
    # LOAD BOOKS
    # =====================================================

    def load_books(self, keyword=""):

        books = self.controller.load_books(keyword)

        self.ui.tableBooks.setRowCount(0)

        for row, book in enumerate(books):

            self.ui.tableBooks.insertRow(row)

            item_title = QTableWidgetItem(
                str(book["title"])
            )

            item_title.setData(
                1000,
                book["id"]
            )

            self.ui.tableBooks.setItem(
                row, 0,
                item_title
            )

            self.ui.tableBooks.setItem(
                row, 1,
                QTableWidgetItem(str(book["category"]))
            )

            self.ui.tableBooks.setItem(
                row, 2,
                QTableWidgetItem(str(book["author"]))
            )

            self.ui.tableBooks.setItem(
                row, 3,
                QTableWidgetItem(str(book["publisher"]))
            )

            self.ui.tableBooks.setItem(
                row, 4,
                QTableWidgetItem(str(book["price"]))
            )

            self.ui.tableBooks.setItem(
                row, 5,
                QTableWidgetItem(str(book["rental_price"]))
            )

            self.ui.tableBooks.setItem(
                row, 6,
                QTableWidgetItem(str(book["quantity"]))
            )

    # =====================================================
    # LOAD SELECTED BOOK
    # =====================================================

    def load_selected_book(self):

        row = self.ui.tableBooks.currentRow()

        if row < 0:
            return

        self.ui.txtBookName.setText(
            self.ui.tableBooks.item(row, 0).text()
        )

        self.ui.txtCategory.setText(
            self.ui.tableBooks.item(row, 1).text()
        )

        self.ui.txtAuthor.setText(
            self.ui.tableBooks.item(row, 2).text()
        )

        self.ui.txtPublisher.setText(
            self.ui.tableBooks.item(row, 3).text()
        )

        self.ui.spinPriceSale.setValue(
            float(self.ui.tableBooks.item(row, 4).text())
        )

        self.ui.spinPriceRent.setValue(
            float(self.ui.tableBooks.item(row, 5).text())
        )

        self.ui.spinStock.setValue(
            int(self.ui.tableBooks.item(row, 6).text())
        )

    # =====================================================
    # ADD BOOK
    # =====================================================

    def add_book(self):

        title = self.ui.txtBookName.text().strip()
        category = self.ui.txtCategory.text().strip()
        author = self.ui.txtAuthor.text().strip()
        publisher = self.ui.txtPublisher.text().strip()

        price = self.ui.spinPriceSale.value()
        rental_price = self.ui.spinPriceRent.value()
        quantity = self.ui.spinStock.value()

        ok, message = self.controller.add_book(
            title,
            category,
            author,
            publisher,
            price,
            rental_price,
            quantity
        )

        QMessageBox.information(
            self,
            "Thông báo",
            message
        )

        if ok:
            self.load_books()
            self.clear_form()

    # =====================================================
    # UPDATE BOOK
    # =====================================================

    def update_book(self):

        row = self.ui.tableBooks.currentRow()

        if row < 0:
            QMessageBox.warning(
                self,
                "Lỗi",
                "Vui lòng chọn sách"
            )
            return

        book_id = self.ui.tableBooks.item(
            row,
            0
        ).data(1000)

        title = self.ui.txtBookName.text().strip()
        category = self.ui.txtCategory.text().strip()
        author = self.ui.txtAuthor.text().strip()
        publisher = self.ui.txtPublisher.text().strip()

        price = self.ui.spinPriceSale.value()
        rental_price = self.ui.spinPriceRent.value()
        quantity = self.ui.spinStock.value()

        ok, message = self.controller.update_book(
            book_id,
            title,
            category,
            author,
            publisher,
            price,
            rental_price,
            quantity
        )

        QMessageBox.information(
            self,
            "Thông báo",
            message
        )

        if ok:
            self.load_books()
            self.clear_form()
            self.ui.tableBooks.clearSelection()

    # =====================================================
    # DELETE BOOK
    # =====================================================

    def delete_book(self):

        row = self.ui.tableBooks.currentRow()

        if row < 0:
            QMessageBox.warning(
                self,
                "Lỗi",
                "Vui lòng chọn sách"
            )
            return

        book_id = self.ui.tableBooks.item(
            row,
            0
        ).data(1000)

        reply = QMessageBox.question(
            self,
            "Xác nhận",
            "Bạn có chắc muốn xóa?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:

            ok, message = self.controller.delete_book(
                book_id
            )

            QMessageBox.information(
                self,
                "Thông báo",
                message
            )

            if ok:
                self.load_books()
                self.clear_form()

    # =====================================================
    # SEARCH
    # =====================================================

    def search_book(self):

        keyword = self.ui.txtSearchBook.text().strip().lower()

        self.load_books(keyword)

    # =====================================================
    # CLEAR FORM
    # =====================================================

    def clear_form(self):

        self.ui.txtBookName.clear()
        self.ui.txtCategory.clear()
        self.ui.txtAuthor.clear()
        self.ui.txtPublisher.clear()
        self.ui.txtSearchBook.clear()
        self.ui.txtSearchCustomer.clear()

        self.ui.spinPriceSale.setValue(0)
        self.ui.spinPriceRent.setValue(0)
        self.ui.spinStock.setValue(0)

    # =====================================================
    # LOGOUT
    # =====================================================

    def logout(self):

        self.login_window.show()

        self.close()