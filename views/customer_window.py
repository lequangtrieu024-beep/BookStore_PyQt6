from PyQt6.QtWidgets import QMainWindow

from ui.ui_customer_window import Ui_MainWindow

from models.database import Database
from controllers.customer_controller import CustomerController


class CustomerWindow(QMainWindow):

    def __init__(self, user, login_window):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # ================= DATABASE =================
        self.db = Database()

        self.user = user
        self.login_window = login_window

        # ================= CONTROLLER =================
        self.controller = CustomerController(
            self,
            user,
            login_window
        )

        self.setWindowTitle("Khách hàng")
        