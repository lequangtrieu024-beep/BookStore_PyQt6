# dialogs/buy_cart_dialog.py

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QTableWidget, QTableWidgetItem,
    QHeaderView, QMessageBox, QWidget, QComboBox, QLineEdit
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont




class BuyCartDialog(QDialog):

    def __init__(self, parent, cart: list, on_checkout, on_validate_promo=None):
        super().__init__(parent)
        self.cart = cart
        self.on_checkout = on_checkout
        self.on_validate_promo = on_validate_promo
        self.confirmed = False
        self.current_discount = 0
        self.current_promo_code = None

        self.setWindowTitle("Giỏ Mua Sách")
        self.setMinimumSize(750, 520)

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
            QLabel#lblTotalFinal {
                font-size: 15px;
                font-weight: bold;
                color: #16a34a;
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
            QLineEdit {
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                padding: 6px 10px;
                background: white;
                font-size: 13px;
            }
            QComboBox {
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                padding: 6px 10px;
                background: white;
                font-size: 13px;
            }
            QPushButton {
                border-radius: 6px;
                padding: 8px 20px;
                font-size: 13px;
                font-weight: bold;
                border: none;
            }
            QPushButton#btnCheckout {
                background-color: #2563eb;
                color: white;
            }
            QPushButton#btnCheckout:hover { background-color: #1d4ed8; }
            QPushButton#btnClear {
                background-color: #ef4444;
                color: white;
            }
            QPushButton#btnClear:hover { background-color: #dc2626; }
            QPushButton#btnClose {
                background-color: #94a3b8;
                color: white;
            }
            QPushButton#btnClose:hover { background-color: #64748b; }
            QPushButton#btnApplyPromo {
                background-color: #f59e0b;
                color: white;
                padding: 6px 14px;
            }
            QPushButton#btnApplyPromo:hover { background-color: #d97706; }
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
        lbl = QLabel("🛍  Giỏ Mua Sách")
        lbl.setObjectName("title")
        layout.addWidget(lbl)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels([
            "Tên Sách", "Đơn Giá", "Số Lượng", "Thành Tiền", "Xóa"
        ])
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.table.setColumnWidth(1, 110)
        self.table.setColumnWidth(2, 80)
        self.table.setColumnWidth(3, 120)
        self.table.setColumnWidth(4, 60)

        layout.addWidget(self.table)

        # Promo row
        promo_row = QHBoxLayout()
        promo_row.setSpacing(8)

        lbl_promo = QLabel("Mã giảm giá:")
        lbl_promo.setFixedWidth(100)
        self.txt_promo = QLineEdit()
        self.txt_promo.setPlaceholderText("Nhập mã KM...")
        self.txt_promo.setFixedWidth(160)

        self.btn_apply_promo = QPushButton("Áp Dụng")
        self.btn_apply_promo.setObjectName("btnApplyPromo")
        self.btn_apply_promo.clicked.connect(self._apply_promo)

        self.lbl_discount = QLabel("")
        self.lbl_discount.setStyleSheet("color: #16a34a; font-weight: bold;")

        promo_row.addWidget(lbl_promo)
        promo_row.addWidget(self.txt_promo)
        promo_row.addWidget(self.btn_apply_promo)
        promo_row.addWidget(self.lbl_discount)
        promo_row.addStretch()
        layout.addLayout(promo_row)

        # Payment method row
        pay_row = QHBoxLayout()
        pay_row.setSpacing(8)

        lbl_pay = QLabel("Thanh toán:")
        lbl_pay.setFixedWidth(100)
        self.combo_payment = QComboBox()
        self.combo_payment.addItems(["QR", "VNPAY"])
        self.combo_payment.setFixedWidth(160)

        pay_row.addWidget(lbl_pay)
        pay_row.addWidget(self.combo_payment)
        pay_row.addStretch()
        layout.addLayout(pay_row)

        # Totals
        total_layout = QVBoxLayout()
        total_layout.setSpacing(2)

        self.lbl_subtotal = QLabel("Tạm tính: 0 đ")
        self.lbl_subtotal.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.lbl_subtotal.setStyleSheet("color: #475569; font-size: 13px;")

        self.lbl_discount_amount = QLabel("")
        self.lbl_discount_amount.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.lbl_discount_amount.setStyleSheet("color: #ef4444; font-size: 13px;")

        self.lbl_total_final = QLabel("Tổng: 0 đ")
        self.lbl_total_final.setObjectName("lblTotalFinal")
        self.lbl_total_final.setAlignment(Qt.AlignmentFlag.AlignRight)

        total_layout.addWidget(self.lbl_subtotal)
        total_layout.addWidget(self.lbl_discount_amount)
        total_layout.addWidget(self.lbl_total_final)
        layout.addLayout(total_layout)

        # Buttons
        btn_row = QHBoxLayout()
        btn_row.setSpacing(10)

        self.btn_clear = QPushButton("🗑  Xóa Tất Cả")
        self.btn_clear.setObjectName("btnClear")
        self.btn_clear.clicked.connect(self._clear_cart)

        self.btn_close = QPushButton("Đóng")
        self.btn_close.setObjectName("btnClose")
        self.btn_close.clicked.connect(self.reject)

        self.btn_checkout = QPushButton("✔  Thanh Toán")
        self.btn_checkout.setObjectName("btnCheckout")
        self.btn_checkout.clicked.connect(self._checkout)

        btn_row.addWidget(self.btn_clear)
        btn_row.addStretch()
        btn_row.addWidget(self.btn_close)
        btn_row.addWidget(self.btn_checkout)
        layout.addLayout(btn_row)

    def _render_cart(self):

        self.table.setRowCount(0)
        subtotal = 0

        for row, item in enumerate(self.cart):
            self.table.insertRow(row)

            self.table.setItem(row, 0, QTableWidgetItem(item["title"]))
            self.table.setItem(row, 1, QTableWidgetItem(f"{item['price']:,.0f} đ"))
            self.table.setItem(row, 2, QTableWidgetItem(str(item["quantity"])))

            line_total = item["price"] * item["quantity"]
            subtotal += line_total
            self.table.setItem(row, 3, QTableWidgetItem(f"{line_total:,.0f} đ"))

            btn_del = QPushButton("✕")
            btn_del.setObjectName("btnRemove")
            btn_del.clicked.connect(lambda _, r=row: self._remove_item(r))

            container = QWidget()
            h = QHBoxLayout(container)
            h.addWidget(btn_del)
            h.setContentsMargins(4, 2, 4, 2)
            self.table.setCellWidget(row, 4, container)

        self._subtotal = subtotal
        final = subtotal - self.current_discount

        self.lbl_subtotal.setText(f"Tạm tính: {subtotal:,.0f} đ")

        if self.current_discount > 0:
            self.lbl_discount_amount.setText(f"Giảm giá: -{self.current_discount:,.0f} đ")
        else:
            self.lbl_discount_amount.setText("")

        self.lbl_total_final.setText(f"Tổng: {final:,.0f} đ")

        is_empty = len(self.cart) == 0
        self.btn_checkout.setEnabled(not is_empty)
        self.btn_clear.setEnabled(not is_empty)

    def _apply_promo(self):

        code = self.txt_promo.text().strip().upper()
        if not code:
            QMessageBox.warning(self, "Lỗi", "Nhập mã giảm giá!")
            return

        if self.on_validate_promo is None:
            return

        ok, msg, discount = self.on_validate_promo(code, self._subtotal)

        if not ok:
            QMessageBox.warning(self, "Lỗi", msg)
            return

        self.current_discount = discount
        self.current_promo_code = code
        self.lbl_discount.setText(f"✓ -{discount:,.0f} đ")
        self._render_cart()

    def _remove_item(self, row):

        if 0 <= row < len(self.cart):
            removed = self.cart.pop(row)
            # Reset promo khi thay đổi giỏ
            self.current_discount = 0
            self.current_promo_code = None
            self.lbl_discount.setText("")
            self.txt_promo.clear()
            QMessageBox.information(self, "Đã xóa", f"Đã xóa '{removed['title']}' khỏi giỏ.")
            self._render_cart()

    def _clear_cart(self):

        reply = QMessageBox.question(
            self, "Xác nhận", "Xóa toàn bộ giỏ mua?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            self.cart.clear()
            self.current_discount = 0
            self.current_promo_code = None
            self.lbl_discount.setText("")
            self.txt_promo.clear()
            self._render_cart()

    # buy_cart_dialog.py - sửa hàm _checkout

    def _checkout(self):

        if not self.cart:
            return

        payment = self.combo_payment.currentText()
        total_after_discount = self._subtotal - self.current_discount

        # Tạo order_id tổng hợp
        order_id = "CART_" + "_".join(str(i["book_id"]) for i in self.cart)

        # Mở dialog thanh toán tương ứng
        if payment == "QR":
            from dialogs.payment_dialog import QRPaymentDialog
            pay_dialog = QRPaymentDialog(self.parent(), order_id, total_after_discount)
        else:
            from dialogs.payment_dialog import BankTransferDialog
            pay_dialog = BankTransferDialog(self.parent(), order_id, total_after_discount)

        result = pay_dialog.exec()

        if not (result and pay_dialog.paid):
            return  # Người dùng hủy — giỏ vẫn còn nguyên

        # Thanh toán xong mới gọi checkout
        ok, msg = self.on_checkout(
            self.cart,
            payment_method=payment,
            promo_code=self.current_promo_code,
            discount_amount=self.current_discount
        )

        QMessageBox.information(self, "Thông báo", msg)

        if ok:
            self.cart.clear()
            self.current_discount = 0
            self.current_promo_code = None
            self.confirmed = True
            self.accept()