from models.user_model import UserModel


class RegisterController:

    def __init__(self, db):

        self.user_model = UserModel(db)

    def register(
        self,
        fullname,
        username,
        password,
        phone,
        email
    ):

        return self.user_model.register(
            fullname,
            username,
            password,
            phone,
            email
        )