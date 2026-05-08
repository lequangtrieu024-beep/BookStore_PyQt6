from PyQt6.QtWidgets import (
    QMainWindow,
    QMessageBox,
    QTableWidgetItem,
    QHeaderView
)

from ui.ui_staff import Ui_MainWindow
from controllers.staff_controller import StaffController


class StaffWindow(QMainWindow):

    def __init__(self, user, login_window):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.setWindowTitle("Trang Nhân Viên")

        self.user = user
        self.login_window = login_window

        self.controller = StaffController(user, login_window)

        self.setup_tables()
        self.setup_events()

        self.load_customers()
        self.load_books()

    # ================= SETUP =================

    def setup_tables(self):

        self.ui.tableCustomer.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.ui.tableBooks.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

    def setup_events(self):

        self.ui.btnSearchCustomer.clicked.connect(self.search_customer)
        self.ui.btnSearchBook.clicked.connect(self.search_books)
        self.ui.btnLoadCustomer.clicked.connect(self.reload_customers)
        self.ui.btnLoadBook.clicked.connect(self.reload_books)
        self.ui.btnLogout.clicked.connect(self.logout)

        # Enter để search
        self.ui.txtSearchCustomer.returnPressed.connect(self.search_customer)
        self.ui.txtSearchBook.returnPressed.connect(self.search_books)

    # ================= CUSTOMERS =================

    def load_customers(self, keyword=""):

        data = self.controller.get_customers(keyword)

        self.ui.tableCustomer.setRowCount(0)
        self.ui.tableCustomer.setColumnCount(5)

        self.ui.tableCustomer.setHorizontalHeaderLabels([
            "ID", "Họ tên", "Username", "Phone", "Email"
        ])

        for row, user in enumerate(data):

            self.ui.tableCustomer.insertRow(row)

            self.ui.tableCustomer.setItem(row, 0, QTableWidgetItem(str(user["id"])))
            self.ui.tableCustomer.setItem(row, 1, QTableWidgetItem(user["fullname"]))
            self.ui.tableCustomer.setItem(row, 2, QTableWidgetItem(user["username"]))
            self.ui.tableCustomer.setItem(row, 3, QTableWidgetItem(user["phone"]))
            self.ui.tableCustomer.setItem(row, 4, QTableWidgetItem(user["email"]))

    def search_customer(self):
        keyword = self.ui.txtSearchCustomer.text().strip()
        self.load_customers(keyword)

    def reload_customers(self):
        self.ui.txtSearchCustomer.clear()
        self.load_customers()

    # ================= BOOKS =================

    def load_books(self, keyword=""):

        data = self.controller.get_books(keyword)

        self.ui.tableBooks.setRowCount(0)
        self.ui.tableBooks.setColumnCount(8)

        self.ui.tableBooks.setHorizontalHeaderLabels([
            "ID", "Tên", "Thể loại", "Tác giả",
            "NXB", "Giá bán", "Giá thuê", "Tồn kho"
        ])

        for row, book in enumerate(data):

            self.ui.tableBooks.insertRow(row)

            self.ui.tableBooks.setItem(row, 0, QTableWidgetItem(str(book["id"])))
            self.ui.tableBooks.setItem(row, 1, QTableWidgetItem(book["title"]))
            self.ui.tableBooks.setItem(row, 2, QTableWidgetItem(book["category"]))
            self.ui.tableBooks.setItem(row, 3, QTableWidgetItem(book["author"]))
            self.ui.tableBooks.setItem(row, 4, QTableWidgetItem(book["publisher"]))
            self.ui.tableBooks.setItem(row, 5, QTableWidgetItem(f"{book['price']:,.0f}"))
            self.ui.tableBooks.setItem(row, 6, QTableWidgetItem(f"{book['rental_price']:,.0f}"))
            self.ui.tableBooks.setItem(row, 7, QTableWidgetItem(str(book["quantity"])))

    def search_books(self):
        keyword = self.ui.txtSearchBook.text().strip()
        self.load_books(keyword)

    def reload_books(self):
        self.ui.txtSearchBook.clear()
        self.load_books()

    # ================= LOGOUT =================

    def logout(self):
        self.login_window.show()
        self.close()