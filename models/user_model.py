import hashlib

class UserModel:

    def __init__(self, db):
        self.db = db

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def login(self, username, password):
        cursor = self.db.conn.cursor()

        hashed = self.hash_password(password)

        cursor.execute("""
            SELECT *
            FROM users
            WHERE username=? AND password=?
        """, (username, hashed))

        return cursor.fetchone()

    def register(self, fullname, username, password, phone, email):

        try:
            cursor = self.db.conn.cursor()
            hashed = self.hash_password(password)

            cursor.execute("""
                INSERT INTO users(fullname, username, password, phone, email)
                VALUES (?, ?, ?, ?, ?)
            """, (fullname, username, hashed, phone, email))

            self.db.conn.commit()
            return True, "Đăng ký thành công"

        except:
            return False, "Username đã tồn tại"

    def get_all_customers(self):

        cursor = self.db.conn.cursor()
        cursor.execute("""
            SELECT * FROM users WHERE role='Khách hàng'
        """)

        return cursor.fetchall()

    def search_customers(self, keyword):

        cursor = self.db.conn.cursor()
        cursor.execute("""
            SELECT * FROM users
            WHERE role='Khách hàng'
            AND (
                fullname LIKE ? OR username LIKE ? OR email LIKE ? OR phone LIKE ? OR address LIKE ?
            )
        """, (
            f"%{keyword}%",
            f"%{keyword}%",
            f"%{keyword}%",
            f"%{keyword}%",
            f"%{keyword}%"
        ))

        return cursor.fetchall()

    def add_customer(self, fullname, username, password, phone, email, address="", birthday="", gender="", note=""):
        try:
            cursor = self.db.conn.cursor()
            cursor.execute("""
                INSERT INTO users(fullname, username, password, phone, email, role, address, birthday, gender, note)
                VALUES (?, ?, ?, ?, ?, 'Khách hàng', ?, ?, ?, ?)
            """, (fullname, username, password, phone, email, address, birthday, gender, note))
            self.db.conn.commit()
            return True, "Thêm khách hàng thành công"
        except Exception as e:
            return False, str(e)

    def delete_customer(self, user_id):

        cursor = self.db.conn.cursor()
        cursor.execute("DELETE FROM users WHERE id=?", (user_id,))

        self.db.conn.commit()

    def toggle_lock(self, user_id, status):

        cursor = self.db.conn.cursor()
        cursor.execute("""
            UPDATE users
            SET is_locked=?
            WHERE id=?
        """, (status, user_id))

        self.db.conn.commit()