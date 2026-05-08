# dialogs/payment_dialog.py

import hashlib
import hmac
import urllib.parse
import webbrowser
from datetime import datetime

import requests
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QWidget
)
from PyQt6.QtGui import QPixmap, QFont
from PyQt6.QtCore import Qt, QTimer


# ========== CẤU HÌNH VIETQR ==========
VIETQR_BANK_ID      = "MB"
VIETQR_ACCOUNT_NO   = "0395239815"
VIETQR_ACCOUNT_NAME = "LE QUANG TRIEU"
# ======================================


class QRPaymentDialog(QDialog):
    """Thanh toán bằng QR chuyển khoản ngân hàng thật"""

    def __init__(self, parent, order_id, amount):
        super().__init__(parent)
        self.order_id = order_id
        self.amount = amount
        self.paid = False

        self.setWindowTitle("Thanh toán QR")
        self.setFixedSize(560, 760)
        self.setModal(True)

        self.setup_ui()
        self.start_countdown()

    def setup_ui(self):

        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(20, 20, 20, 20)

        lbl_header = QLabel("Quét mã QR để thanh toán")
        lbl_header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_header.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        layout.addWidget(lbl_header)

        lbl_sub = QLabel("Mở app ngân hàng bất kỳ → Quét mã")
        lbl_sub.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_sub.setStyleSheet("color: #666; font-size: 11px;")
        layout.addWidget(lbl_sub)

        self.qr_label = QLabel("Đang tải mã QR...")
        self.qr_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.qr_label.setFixedHeight(240)
        layout.addWidget(self.qr_label)

        self.load_vietqr()

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Sunken)
        layout.addWidget(line)

        info_widget = QWidget()
        info_layout = QVBoxLayout(info_widget)
        info_layout.setSpacing(5)

        def info_row(label, value, bold_value=False):
            row = QHBoxLayout()
            lbl = QLabel(label)
            lbl.setStyleSheet("color: #666; font-size: 11px;")
            val = QLabel(value)
            val.setStyleSheet(
                f"font-size: 11px; {'font-weight: bold;' if bold_value else ''}"
            )
            val.setAlignment(Qt.AlignmentFlag.AlignRight)
            row.addWidget(lbl)
            row.addWidget(val)
            info_layout.addLayout(row)

        info_row("Ngân hàng:", VIETQR_BANK_ID)
        info_row("Số tài khoản:", VIETQR_ACCOUNT_NO)
        info_row("Chủ tài khoản:", VIETQR_ACCOUNT_NAME)
        info_row("Nội dung CK:", f"THANHTOAN {self.order_id}")
        info_row("Số tiền:", f"{self.amount:,} VND", bold_value=True)

        layout.addWidget(info_widget)

        self.lbl_countdown = QLabel("Hết hạn sau: 10:00")
        self.lbl_countdown.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_countdown.setStyleSheet("color: #e74c3c; font-size: 12px;")
        layout.addWidget(self.lbl_countdown)

        btn_layout = QHBoxLayout()

        btn_confirm = QPushButton("✓ Tôi đã chuyển khoản xong")
        btn_confirm.setFixedHeight(40)
        btn_confirm.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                border-radius: 6px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #219a52; }
        """)
        btn_confirm.clicked.connect(self.confirm_payment)

        btn_cancel = QPushButton("Hủy")
        btn_cancel.setFixedHeight(40)
        btn_cancel.setFixedWidth(80)
        btn_cancel.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border-radius: 6px;
                font-size: 13px;
            }
            QPushButton:hover { background-color: #c0392b; }
        """)
        btn_cancel.clicked.connect(self.reject)

        btn_layout.addWidget(btn_confirm)
        btn_layout.addWidget(btn_cancel)
        layout.addLayout(btn_layout)

    def load_vietqr(self):
        try:
            url = (
                f"https://img.vietqr.io/image/"
                f"{VIETQR_BANK_ID}-{VIETQR_ACCOUNT_NO}-compact2.png"
                f"?amount={self.amount}"
                f"&addInfo=THANHTOAN%20{self.order_id}"
                f"&accountName={VIETQR_ACCOUNT_NAME.replace(' ', '%20')}"
            )
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                pixmap = QPixmap()
                pixmap.loadFromData(response.content)
                self.qr_label.setPixmap(
                    pixmap.scaled(
                        220, 220,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation
                    )
                )
            else:
                self.qr_label.setText("Không tải được QR\nKiểm tra kết nối mạng")
        except Exception as e:
            self.qr_label.setText(f"Lỗi: {str(e)}")

    def start_countdown(self):
        self.remaining = 600
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(1000)

    def tick(self):
        self.remaining -= 1
        m, s = divmod(self.remaining, 60)
        self.lbl_countdown.setText(f"Hết hạn sau: {m:02d}:{s:02d}")
        if self.remaining <= 0:
            self.timer.stop()
            self.reject()

    def confirm_payment(self):
        self.paid = True
        self.timer.stop()
        self.accept()


# ======================================================

class BankTransferDialog(QDialog):

    def __init__(self, parent, order_id, amount):
        super().__init__(parent)
        self.order_id = order_id
        self.amount = amount
        self.paid = False

        self.setWindowTitle("Thanh toán chuyển khoản")
        self.setFixedSize(460, 720)
        self.setModal(True)

        self.setup_ui()

    def setup_ui(self):

        layout = QVBoxLayout(self)
        layout.setSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)

        # Header
        header = QWidget()
        header.setFixedHeight(60)
        header.setStyleSheet("background-color: #1a73e8;")
        header_layout = QHBoxLayout(header)

        lbl_logo = QLabel("🏦  Thanh toán chuyển khoản")
        lbl_logo.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        lbl_logo.setStyleSheet("color: white;")
        header_layout.addWidget(lbl_logo)
        layout.addWidget(header)

        # Body
        body = QWidget()
        body.setStyleSheet("background-color: #f5f8ff;")
        body_layout = QVBoxLayout(body)
        body_layout.setContentsMargins(24, 16, 24, 16)
        body_layout.setSpacing(10)

        # ===== BƯỚC 1: Nhập thông tin =====
        lbl_step1 = QLabel("Bước 1 — Nhập thông tin ngân hàng của bạn")
        lbl_step1.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        lbl_step1.setStyleSheet("color: #1a73e8;")
        body_layout.addWidget(lbl_step1)

        # Chọn ngân hàng
        from PyQt6.QtWidgets import QComboBox, QLineEdit

        lbl_bank = QLabel("Ngân hàng:")
        lbl_bank.setStyleSheet("font-size: 11px; color: #333;")
        body_layout.addWidget(lbl_bank)

        self.combo_bank = QComboBox()
        self.combo_bank.setFixedHeight(36)
        self.combo_bank.setStyleSheet("""
            QComboBox {
                border: 1px solid #ccc;
                border-radius: 6px;
                padding: 4px 10px;
                font-size: 12px;
                background: white;
            }
        """)
        banks = [
            "MB - MBBank",
            "VCB - Vietcombank",
            "TCB - Techcombank",
            "ACB - ACB Bank",
            "TPB - TPBank",
            "VTB - VietinBank",
            "BIDV - BIDV",
            "AGR - Agribank",
            "VPB - VPBank",
            "STB - Sacombank",
            "OCB - OCB Bank",
            "MSB - MSB Bank",
            "HDB - HDBank",
            "SHB - SHB Bank",
        ]
        self.combo_bank.addItems(banks)
        body_layout.addWidget(self.combo_bank)

        # Nhập STK
        lbl_stk = QLabel("Số tài khoản của bạn:")
        lbl_stk.setStyleSheet("font-size: 11px; color: #333;")
        body_layout.addWidget(lbl_stk)

        self.txt_stk = QLineEdit()
        self.txt_stk.setFixedHeight(36)
        self.txt_stk.setPlaceholderText("Nhập số tài khoản...")
        self.txt_stk.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ccc;
                border-radius: 6px;
                padding: 4px 10px;
                font-size: 12px;
                background: white;
            }
            QLineEdit:focus { border-color: #1a73e8; }
        """)
        body_layout.addWidget(self.txt_stk)

        # Tên chủ TK
        lbl_name = QLabel("Tên chủ tài khoản:")
        lbl_name.setStyleSheet("font-size: 11px; color: #333;")
        body_layout.addWidget(lbl_name)

        self.txt_name = QLineEdit()
        self.txt_name.setFixedHeight(36)
        self.txt_name.setPlaceholderText("Nhập tên chủ tài khoản...")
        self.txt_name.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ccc;
                border-radius: 6px;
                padding: 4px 10px;
                font-size: 12px;
                background: white;
            }
            QLineEdit:focus { border-color: #1a73e8; }
        """)
        body_layout.addWidget(self.txt_name)

        # Nút tạo QR
        btn_gen = QPushButton("🔄  Tạo mã QR thanh toán")
        btn_gen.setFixedHeight(40)
        btn_gen.setStyleSheet("""
            QPushButton {
                background-color: #1a73e8;
                color: white;
                border-radius: 6px;
                font-size: 12px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #1558c0; }
        """)
        btn_gen.clicked.connect(self.generate_qr)
        body_layout.addWidget(btn_gen)

        # ===== BƯỚC 2: Hiện QR =====
        lbl_step2 = QLabel("Bước 2 — Quét mã QR bằng app ngân hàng")
        lbl_step2.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        lbl_step2.setStyleSheet("color: #1a73e8;")
        body_layout.addWidget(lbl_step2)

        # Số tiền
        lbl_amount = QLabel(f"Số tiền: {self.amount:,} VND")
        lbl_amount.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_amount.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        lbl_amount.setStyleSheet("color: #1a73e8;")
        body_layout.addWidget(lbl_amount)

        # QR label
        self.qr_label = QLabel("← Nhập thông tin rồi nhấn 'Tạo mã QR'")
        self.qr_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.qr_label.setFixedHeight(240)
        self.qr_label.setStyleSheet("""
            background-color: white;
            border: 2px dashed #ccc;
            border-radius: 8px;
            color: #999;
            font-size: 11px;
        """)
        body_layout.addWidget(self.qr_label)

    

        # Buttons
        btn_confirm = QPushButton("✓ Tôi đã chuyển khoản xong")
        btn_confirm.setFixedHeight(40)
        btn_confirm.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                border-radius: 6px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #219a52; }
        """)
        btn_confirm.clicked.connect(self.confirm_payment)
        body_layout.addWidget(btn_confirm)

        btn_cancel = QPushButton("Hủy")
        btn_cancel.setFixedHeight(34)
        btn_cancel.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #e74c3c;
                border: 1px solid #e74c3c;
                border-radius: 6px;
            }
            QPushButton:hover { background-color: #fdecea; }
        """)
        btn_cancel.clicked.connect(self.reject)
        body_layout.addWidget(btn_cancel)

        layout.addWidget(body)

    def generate_qr(self):

        from PyQt6.QtWidgets import QMessageBox

        stk  = self.txt_stk.text().strip()
        name = self.txt_name.text().strip()
        bank = self.combo_bank.currentText().split(" - ")[0]  # Lấy mã VD: "MB"

        if not stk:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập số tài khoản!")
            return

        if not name:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập tên chủ tài khoản!")
            return

        self.qr_label.setText("Đang tạo mã QR...")

        try:
            url = (
                f"https://img.vietqr.io/image/"
                f"{bank}-{stk}-compact2.png"
                f"?amount={self.amount}"
                f"&addInfo=THANHTOAN%20{self.order_id}"
                f"&accountName={name.replace(' ', '%20')}"
            )
            response = requests.get(url, timeout=10)

            if response.status_code == 200:
                pixmap = QPixmap()
                pixmap.loadFromData(response.content)
                self.qr_label.setStyleSheet(
                    "background-color: white; border: 2px solid #27ae60; border-radius: 8px;"
                )
                self.qr_label.setPixmap(
                    pixmap.scaled(
                        210, 210,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation
                    )
                )
            else:
                self.qr_label.setText("Không tạo được QR\nKiểm tra lại thông tin")

        except Exception as e:
            self.qr_label.setText(f"Lỗi: {str(e)}")

    def confirm_payment(self):
        self.paid = True
        self.accept()