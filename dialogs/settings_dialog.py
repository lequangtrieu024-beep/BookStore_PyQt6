from PyQt6.QtWidgets import (
    QDialog, QLabel, QPushButton, QLineEdit, QTextEdit, QVBoxLayout,
    QHBoxLayout, QFileDialog, QMessageBox, QWidget
)
from PyQt6.QtGui import QPixmap
import os
import shutil


class SettingsDialog(QDialog):
    def __init__(self, parent: QWidget, db, user_id):
        super().__init__(parent)
        self.db = db
        self.user_id = user_id
        self.setWindowTitle("Cài đặt tài khoản")

        self.avatar_label = QLabel()
        self.avatar_label.setFixedSize(150, 150)
        self.avatar_label.setStyleSheet("border: 1px solid #ccc; background: #fff;")

        self.btn_choose_avatar = QPushButton("Chọn ảnh")
        self.btn_choose_avatar.clicked.connect(self.choose_avatar)

        self.input_fullname = QLineEdit()
        self.input_email = QLineEdit()
        self.input_phone = QLineEdit()
        self.input_address = QLineEdit()

        self.help_text = QTextEdit()
        self.help_text.setReadOnly(True)
        self.help_text.setHtml(
            "<b>Hướng dẫn:</b><ul>" 
            "<li>Đổi ảnh hồ sơ bằng nút 'Chọn ảnh'.</li>"
            "<li>Sửa thông tin cá nhân và nhấn Lưu để cập nhật.</li>"
            "</ul>"
        )

        self.btn_save = QPushButton("Lưu")
        self.btn_save.clicked.connect(self.save)
        self.btn_cancel = QPushButton("Hủy")
        self.btn_cancel.clicked.connect(self.reject)

        avatar_layout = QVBoxLayout()
        avatar_layout.addWidget(self.avatar_label)
        avatar_layout.addWidget(self.btn_choose_avatar)

        fields_layout = QVBoxLayout()
        fields_layout.addWidget(QLabel("Họ tên:"))
        fields_layout.addWidget(self.input_fullname)
        fields_layout.addWidget(QLabel("Email:"))
        fields_layout.addWidget(self.input_email)
        fields_layout.addWidget(QLabel("Số điện thoại:"))
        fields_layout.addWidget(self.input_phone)
        fields_layout.addWidget(QLabel("Địa chỉ:"))
        fields_layout.addWidget(self.input_address)

        top_layout = QHBoxLayout()
        top_layout.addLayout(avatar_layout)
        top_layout.addLayout(fields_layout)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.btn_save)
        buttons_layout.addWidget(self.btn_cancel)

        main = QVBoxLayout()
        main.addLayout(top_layout)
        main.addWidget(QLabel("Giúp đỡ"))
        main.addWidget(self.help_text)
        main.addLayout(buttons_layout)

        self.setLayout(main)

        self.selected_avatar_path = None
        self.load_user()

    def load_user(self):
        cursor = self.db.conn.cursor()
        cursor.execute("SELECT fullname, email, phone, address, avatar_path FROM users WHERE id=?", (self.user_id,))
        row = cursor.fetchone()
        if not row:
            return
        self.input_fullname.setText(row["fullname"] or "")
        self.input_email.setText(row["email"] or "")
        self.input_phone.setText(row["phone"] or "")
        self.input_address.setText(row["address"] or "")
        avatar = row["avatar_path"]
        if avatar and os.path.exists(avatar):
            pix = QPixmap(avatar).scaled(self.avatar_label.width(), self.avatar_label.height())
            self.avatar_label.setPixmap(pix)

    def choose_avatar(self):
        fname, _ = QFileDialog.getOpenFileName(self, "Chọn ảnh", "", "Images (*.png *.jpg *.jpeg)")
        if not fname:
            return
        pix = QPixmap(fname).scaled(self.avatar_label.width(), self.avatar_label.height())
        self.avatar_label.setPixmap(pix)
        self.selected_avatar_path = fname

    def save(self):
        fullname = self.input_fullname.text().strip()
        email = self.input_email.text().strip()
        phone = self.input_phone.text().strip()
        address = self.input_address.text().strip()

        avatar_db_path = None
        if self.selected_avatar_path:
            avatars_dir = os.path.join(os.getcwd(), "avatars")
            os.makedirs(avatars_dir, exist_ok=True)
            dest = os.path.join(avatars_dir, f"user_{self.user_id}" + os.path.splitext(self.selected_avatar_path)[1])
            try:
                shutil.copy(self.selected_avatar_path, dest)
                avatar_db_path = dest
            except Exception as e:
                QMessageBox.warning(self, "Lỗi", f"Không lưu được ảnh: {e}")
                return

        # update DB
        if avatar_db_path:
            self.db.execute(
                "UPDATE users SET fullname=?, email=?, phone=?, address=?, avatar_path=? WHERE id=?",
                (fullname, email, phone, address, avatar_db_path, self.user_id)
            )
        else:
            self.db.execute(
                "UPDATE users SET fullname=?, email=?, phone=?, address=? WHERE id=?",
                (fullname, email, phone, address, self.user_id)
            )

        QMessageBox.information(self, "Thành công", "Đã lưu cài đặt.")
        self.accept()
