from PyQt6.QtWidgets import (
    QMainWindow,
    QTableWidgetItem,
    QHeaderView
)

from models.database import Database
from ui.ui_history import Ui_MainWindow
from controllers.history_controller import HistoryController


class HistoryWindow(QMainWindow):
    def __init__(self, user):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.user = user

        self.setWindowTitle("Lịch sử giao dịch")

        self.db = Database()
        self.controller = HistoryController(self.db)

        # ================= SALES TABLE =================
        self.ui.tableSales.setColumnCount(4)
        self.ui.tableSales.setHorizontalHeaderLabels([
            "Sách", "Số lượng", "Giá", "Ngày"
        ])

        self.ui.tableSales.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        # ================= RENT TABLE =================
        self.ui.tableRent.setColumnCount(5)
        self.ui.tableRent.setHorizontalHeaderLabels([
            "Sách",
            "Số lượng",
            "Ngày thuê",
            "Ngày trả",
            "Trạng thái"
        ])

        self.ui.tableRent.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.load_history()

    # ==================================================
    # LOAD HISTORY
    # ==================================================
    def load_history(self):
        user_id = self.user["id"]

        sales = self.controller.get_sales_history(user_id)
        rentals = self.controller.get_rental_history(user_id)

        self.load_sales_table(sales)
        self.load_rent_table(rentals)

    # ==================================================
    # LOAD SALES TABLE
    # ==================================================
    def load_sales_table(self, sales):
        self.ui.tableSales.setRowCount(0)

        for row, sale in enumerate(sales):
            self.ui.tableSales.insertRow(row)

            self.ui.tableSales.setItem(row, 0, QTableWidgetItem(str(sale["title"])))
            self.ui.tableSales.setItem(row, 1, QTableWidgetItem(str(sale["quantity"])))
            self.ui.tableSales.setItem(row, 2, QTableWidgetItem(str(sale["total"])))
            self.ui.tableSales.setItem(row, 3, QTableWidgetItem(str(sale["created_at"])))

    # ==================================================
    # LOAD RENT TABLE
    # ==================================================
    def load_rent_table(self, rentals):
        self.ui.tableRent.setRowCount(0)

        for row, rental in enumerate(rentals):
            self.ui.tableRent.insertRow(row)

            self.ui.tableRent.setItem(row, 0, QTableWidgetItem(str(rental.get("book_title", ""))))
            self.ui.tableRent.setItem(row, 1, QTableWidgetItem(str(rental.get("quantity", ""))))
            self.ui.tableRent.setItem(row, 2, QTableWidgetItem(str(rental.get("rent_date", ""))))
            self.ui.tableRent.setItem(row, 3, QTableWidgetItem(str(rental.get("return_date", "") or "")))
            self.ui.tableRent.setItem(row, 4, QTableWidgetItem(str(rental.get("status", ""))))