# dialogs/rent_cart_dialog.py

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QTableWidget, QTableWidgetItem,
    QHeaderView, QSpinBox, QMessageBox, QWidget
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QFont


class RentCartDialog(QDialog):

    def __init__(self, parent, cart: list, on_checkout):
        super().__init__(parent)
        self.cart = cart          # list of dict: {book_id, title, quantity, rent_days}
        self.on_checkout = on_checkout
        self.confirmed = False

        self.setWindowTitle("Giỏ Thuê Sách")
        self.setMinimumSize(700, 450)
        self.setStyleSheet("""
            QDialog {
                background-color: #f1f5f9;
            }
            QLabel#title {
                font-size: 18px;
                font-weight: bold;
                color: #1e293b;
                padding: 8px 0;
            }
            QTableWidget {
                background-color: white;
                alternate-background-color: #f8fafc;
                gridline-color: #e2e8f0;
                font-size: 13px;
                border-radius: 8px;
            }
            QHeaderView::section {
                background-color: #1e293b;
                color: white;
                padding: 8px;
                font-weight: bold;
                border: none;
            }
            QPushButton {
                border-radius: 6px;
                padding: 8px 20px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton#btnCheckout {
                background-color: #2563eb;
                color: white;
            }
            QPushButton#btnCheckout:hover {
                background-color: #1d4ed8;
            }
            QPushButton#btnClear {
                background-color: #ef4444;
                color: white;
            }
            QPushButton#btnClear:hover {
                background-color: #dc2626;
            }
            QPushButton#btnClose {
                background-color: #94a3b8;
                color: white;
            }
            QPushButton#btnClose:hover {
                background-color: #64748b;
            }
            QPushButton#btnRemove {
                background-color: #fee2e2;
                color: #dc2626;
                border: 1px solid #fca5a5;
                padding: 4px 10px;
            }
        """)

        self._build_ui()
        self._render_cart()

    def _build_ui(self):

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 16)
        layout.setSpacing(12)

        # Title
        lbl = QLabel("🛒  Giỏ Thuê Sách")
        lbl.setObjectName("title")
        layout.addWidget(lbl)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels([
            "Tên Sách", "Số Lượng", "Số Ngày", "Thành Tiền", "Xóa"
        ])
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.table.setColumnWidth(1, 90)
        self.table.setColumnWidth(2, 90)
        self.table.setColumnWidth(3, 120)
        self.table.setColumnWidth(4, 70)

        layout.addWidget(self.table)

        # Total label
        self.lbl_total = QLabel("Tổng: 0 đ")
        self.lbl_total.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.lbl_total.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        self.lbl_total.setStyleSheet("color: #2563eb; padding: 4px 0;")
        layout.addWidget(self.lbl_total)

        # Buttons
        btn_row = QHBoxLayout()
        btn_row.setSpacing(10)

        self.btn_clear = QPushButton("🗑  Xóa Tất Cả")
        self.btn_clear.setObjectName("btnClear")
        self.btn_clear.clicked.connect(self._clear_cart)

        self.btn_close = QPushButton("Đóng")
        self.btn_close.setObjectName("btnClose")
        self.btn_close.clicked.connect(self.reject)

        self.btn_checkout = QPushButton("✔  Xác Nhận Thuê")
        self.btn_checkout.setObjectName("btnCheckout")
        self.btn_checkout.clicked.connect(self._checkout)

        btn_row.addWidget(self.btn_clear)
        btn_row.addStretch()
        btn_row.addWidget(self.btn_close)
        btn_row.addWidget(self.btn_checkout)

        layout.addLayout(btn_row)

    def _render_cart(self):

        self.table.setRowCount(0)
        total = 0

        for row, item in enumerate(self.cart):
            self.table.insertRow(row)

            # Tên sách
            self.table.setItem(row, 0, QTableWidgetItem(item["title"]))

            # Số lượng
            self.table.setItem(row, 1, QTableWidgetItem(str(item["quantity"])))

            # Số ngày
            self.table.setItem(row, 2, QTableWidgetItem(str(item["rent_days"])))

            # Thành tiền (nếu có rental_price)
            rental_price = item["price"] or 0
            quantity = item["quantity"] or 0
            rent_days = item["rent_days"] or 0

            subtotal = rental_price * quantity * rent_days
            total += subtotal
            self.table.setItem(row, 3, QTableWidgetItem(f"{subtotal:,.0f} đ"))

            # Nút xóa
            btn_del = QPushButton("✕")
            btn_del.setObjectName("btnRemove")
            btn_del.clicked.connect(lambda _, r=row: self._remove_item(r))

            container = QWidget()
            h = QHBoxLayout(container)
            h.addWidget(btn_del)
            h.setContentsMargins(4, 2, 4, 2)
            self.table.setCellWidget(row, 4, container)

        self.lbl_total.setText(f"Tổng: {total:,.0f} đ")

        # Disable nút nếu giỏ trống
        is_empty = len(self.cart) == 0
        self.btn_checkout.setEnabled(not is_empty)
        self.btn_clear.setEnabled(not is_empty)

    def _remove_item(self, row):

        if 0 <= row < len(self.cart):
            removed = self.cart.pop(row)
            QMessageBox.information(self, "Đã xóa", f"Đã xóa '{removed['title']}' khỏi giỏ.")
            self._render_cart()

    def _clear_cart(self):

        reply = QMessageBox.question(
            self, "Xác nhận", "Xóa toàn bộ giỏ thuê?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            self.cart.clear()
            self._render_cart()

    def _checkout(self):

        if not self.cart:
            return

        reply = QMessageBox.question(
            self, "Xác nhận thuê",
            f"Xác nhận thuê {len(self.cart)} sách?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            ok, msg = self.on_checkout(self.cart)
            QMessageBox.information(self, "Thông báo", msg)
            if ok:
                self.cart.clear()
                self.confirmed = True
                self.accept()