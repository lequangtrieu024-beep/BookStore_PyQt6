from models.user_model import UserModel
from models.book_model import BookModel


class StaffController:

    def __init__(self, user, login_window):

        self.user = user
        self.login_window = login_window

        self.user_model = UserModel()
        self.book_model = BookModel()

    # ================= CUSTOMERS =================

    def get_customers(self, keyword=""):
        return self.user_model.search_customer_staff(keyword)

    # ================= BOOKS =================

    def get_books(self, keyword=""):
        return self.book_model.search_books(keyword)