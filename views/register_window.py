from PyQt6.QtWidgets import (
    QMainWindow,
    QMessageBox,
    QLineEdit
)

from PyQt6.QtGui import QIcon, QAction

from ui.ui_register import Ui_MainWindow

from models.database import Database
from controllers.register_controller import RegisterController


class RegisterWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # ================= DATABASE =================
        self.db = Database()

        # ================= CONTROLLER =================
        self.controller = RegisterController(
            self.db
        )

        self.setWindowTitle("Đăng ký")

        # ================= PASSWORD STATE =================
        self.password_visible = False

        # ================= EYE ICON =================
        self.toggle_action = QAction(self)
        self.toggle_action.setIcon(
            QIcon("icons/eye.png")
        )

        self.ui.txtPassword.addAction(
            self.toggle_action,
            QLineEdit.ActionPosition.TrailingPosition
        )

        self.ui.txtConfirm.addAction(
            self.toggle_action,
            QLineEdit.ActionPosition.TrailingPosition
        )

        # ================= PLACEHOLDER =================
        self.ui.txtFullname.setPlaceholderText(
            "Nhập họ tên..."
        )

        self.ui.txtUsername.setPlaceholderText(
            "Nhập username..."
        )

        self.ui.txtPassword.setPlaceholderText(
            "Nhập mật khẩu..."
        )

        self.ui.txtConfirm.setPlaceholderText(
            "Nhập lại mật khẩu..."
        )

        self.ui.txtPhone.setPlaceholderText(
            "Nhập số điện thoại..."
        )

        self.ui.txtEmail.setPlaceholderText(
            "Nhập email..."
        )

        # ================= CONNECT =================
        self.toggle_action.triggered.connect(
            self.toggle_password
        )

        self.ui.btnRegister.clicked.connect(
            self.register
        )

    # =====================================================
    # TOGGLE PASSWORD
    # =====================================================

    def toggle_password(self):

        self.password_visible = not self.password_visible

        if self.password_visible:

            self.ui.txtPassword.setEchoMode(
                QLineEdit.EchoMode.Normal
            )

            self.ui.txtConfirm.setEchoMode(
                QLineEdit.EchoMode.Normal
            )

            self.toggle_action.setIcon(
                QIcon("icons/eye_off.png")
            )

        else:

            self.ui.txtPassword.setEchoMode(
                QLineEdit.EchoMode.Password
            )

            self.ui.txtConfirm.setEchoMode(
                QLineEdit.EchoMode.Password
            )

            self.toggle_action.setIcon(
                QIcon("icons/eye.png")
            )

    # =====================================================
    # REGISTER
    # =====================================================

    def register(self):

        fullname = self.ui.txtFullname.text().strip()
        username = self.ui.txtUsername.text().strip()
        password = self.ui.txtPassword.text()
        confirm = self.ui.txtConfirm.text()
        phone = self.ui.txtPhone.text().strip()
        email = self.ui.txtEmail.text().strip()

        # ================= VALIDATE =================

        if not fullname or not username or not password:

            QMessageBox.warning(
                self,
                "Lỗi",
                "Không được để trống"
            )

            return

        if password != confirm:

            QMessageBox.warning(
                self,
                "Lỗi",
                "Mật khẩu không khớp"
            )

            return

        if len(password) < 8:

            QMessageBox.warning(
                self,
                "Lỗi",
                "Mật khẩu tối thiểu 8 ký tự"
            )

            return

        # ================= REGISTER =================

        success, message = self.controller.register(
            fullname,
            username,
            password,
            phone,
            email
        )

        # ================= RESULT =================

        if success:

            QMessageBox.information(
                self,
                "Thành công",
                message
            )

            self.close()

        else:

            QMessageBox.warning(
                self,
                "Lỗi",
                message
            )