from models.user_model import UserModel


class LoginController:
    def __init__(self, db):
        self.user_model = UserModel(db)
        self.db = db 
       

    def login(self, username, password):

        cursor = self.db.conn.cursor()

        cursor.execute("""
            SELECT * FROM users
            WHERE username = ? AND password = ?
        """, (username, self.db.hash_password(password)))

        user = cursor.fetchone()

        if not user:
            return None, "Sai tài khoản hoặc mật khẩu"

        # 🔥 CHECK KHÓA TÀI KHOẢN
        if user["is_locked"] == 1:
            return None, "Tài khoản đã bị khóa"

        return user, "Đăng nhập thành công"

    def reset_password(self, current_username, new_username, new_password):
        cursor = self.db.conn.cursor()
        cursor.execute("""
            SELECT * FROM users
            WHERE username = ? OR phone = ?
        """, (current_username, current_username))

        user = cursor.fetchone()
        if not user:
            return False, "Không tìm thấy tài khoản"

        if current_username != new_username:
            cursor.execute("""
                SELECT * FROM users
                WHERE username = ?
            """, (new_username,))
            if cursor.fetchone():
                return False, "Tên đăng nhập mới đã tồn tại"

        hashed = self.db.hash_password(new_password)
        try:
            cursor.execute("""
                UPDATE users
                SET username = ?, password = ?, password_plain = ?
                WHERE id = ?
            """, (new_username, hashed, new_password, user["id"]))
            self.db.conn.commit()
            return True, "Đổi tên đăng nhập và mật khẩu thành công"
        except Exception as e:
            return False, str(e)


        user = cursor.fetchone()
        if not user:
            return False, "Không tìm thấy tài khoản"

        hashed = self.db.hash_password(new_password)
        try:
            cursor.execute("""
                UPDATE users
                SET password = ?, password_plain = ?
                WHERE username = ?
            """, (hashed, new_password, username))
            self.db.conn.commit()
            return True, "Đổi mật khẩu thành công"
        except Exception as e:
            return False, str(e)