from PyQt6.QtWidgets import (
    QMainWindow,
    QMessageBox,
    QLineEdit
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