from PyQt6.QtWidgets import (
    QMainWindow,
    QMessageBox,
    QLineEdit,
    QInputDialog
)

from PyQt6.QtGui import (
    QAction,
    QIcon
)

from ui.ui_login import Ui_MainWindow

from models.database import Database
from controllers.login_controller import LoginController

from views.admin_window import AdminWindow
from views.customer_window import CustomerWindow
from views.register_window import RegisterWindow
from views.staff_window import StaffWindow


class LoginWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.move(200, 0)

        self.db = Database()

        self.controller = LoginController(
            self.db
        )

        # ================= WINDOW =================
        self.setWindowTitle("Đăng nhập")
        # ================= ENTER LOGIN =================
        self.ui.txtUsername.returnPressed.connect(self.login)
        self.ui.txtPassword.returnPressed.connect(self.login)
        # ============  ===== PASSWORD =================
        self.password_visible = False

        self.toggle_action = QAction(self)
        self.toggle_action.setIcon(
            QIcon("icons/eye.png")
        )

        self.ui.txtPassword.addAction(
            self.toggle_action,
            QLineEdit.ActionPosition.TrailingPosition
        )

        # ================= BUTTONS =================
        self.ui.btnLogin.clicked.connect(
            self.login
        )

        self.ui.btnForgotPassword.clicked.connect(
            self.forgot_password
        )
        self.ui.btnForgotPassword.setStyleSheet(
            "background: transparent; color: white; border: none; text-decoration: underline; font-size: 13px;"
        )

        self.ui.btnRegister.clicked.connect(
            self.open_register
        )

        self.toggle_action.triggered.connect(
            self.toggle_password
        )

        # ================= PLACEHOLDER =================
        self.ui.txtUsername.setPlaceholderText(
            "Nhập tài khoản..."
        )

        self.ui.txtPassword.setPlaceholderText(
            "Nhập mật khẩu..."
        )

    # =====================================================
    # SHOW / HIDE PASSWORD
    # =====================================================

    def toggle_password(self):

        self.password_visible = not self.password_visible

        if self.password_visible:

            self.ui.txtPassword.setEchoMode(
                QLineEdit.EchoMode.Normal
            )

            self.toggle_action.setIcon(
                QIcon("icons/eye_off.png")
            )

        else:

            self.ui.txtPassword.setEchoMode(
                QLineEdit.EchoMode.Password
            )

            self.toggle_action.setIcon(
                QIcon("icons/eye.png")
            )

    # =====================================================
    # OPEN REGISTER
    # =====================================================

    def open_register(self):

        self.register_window = RegisterWindow()
        self.register_window.show()

    # =====================================================
    # FORGOT PASSWORD
    # =====================================================

    def forgot_password(self):
        identifier = self.ui.txtUsername.text().strip()
        if not identifier:
            identifier, ok = QInputDialog.getText(
                self,
                "Quên mật khẩu",
                "Nhập tên đăng nhập hoặc số điện thoại hiện tại:",
            )
            if not ok or not identifier.strip():
                return
            identifier = identifier.strip()

        new_username, ok = QInputDialog.getText(
            self,
            "Quên mật khẩu",
            "Nhập tên đăng nhập mới:",
        )
        if not ok or not new_username.strip():
            QMessageBox.warning(
                self,
                "Lỗi",
                "Tên đăng nhập mới không được để trống"
            )
            return

        new_password, ok = QInputDialog.getText(
            self,
            "Quên mật khẩu",
            "Nhập mật khẩu mới:",
            QLineEdit.EchoMode.Password
        )
        if not ok or not new_password.strip():
            QMessageBox.warning(
                self,
                "Lỗi",
                "Mật khẩu mới không được để trống"
            )
            return

        confirm_password, ok = QInputDialog.getText(
            self,
            "Quên mật khẩu",
            "Xác nhận mật khẩu mới:",
            QLineEdit.EchoMode.Password
        )
        if not ok or new_password != confirm_password:
            QMessageBox.warning(
                self,
                "Lỗi",
                "Mật khẩu xác nhận không khớp"
            )
            return

        success, message = self.controller.reset_password(
            identifier,
            new_username.strip(),
            new_password
        )
        if success:
            QMessageBox.information(
                self,
                "Thành công",
                message
            )
        else:
            QMessageBox.warning(
                self,
                "Lỗi",
                message
            )

    # =====================================================
    # LOGIN
    # =====================================================

    def login(self):

        username = self.ui.txtUsername.text().strip()
        password = self.ui.txtPassword.text().strip()

        user, message = self.controller.login(
            username,
            password
        )

        if not user:

            QMessageBox.warning(
                self,
                "Lỗi",
                message
            )

            return

        role = user["role"]

        # ================= ADMIN =================

        if role == "Quản lý":

            self.window = AdminWindow(
                user,
                self
            )

        # ================= CUSTOMER =================

        elif role == "Khách hàng":

            self.window = CustomerWindow(
                user,
                self
            )

        # ================= STAFF =================

        else:

            self.window = StaffWindow(
                user,
                self
            )

        self.window.show()
        self.hide()