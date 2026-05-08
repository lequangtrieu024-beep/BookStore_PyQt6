
import sqlite3

class Database:
    def __init__(self):
        self.conn = sqlite3.connect("bookstore.db")
        self.conn.row_factory = sqlite3.Row

        self.create_tables()
        self.create_default_admin()

    # ================= FIX NẰM TRONG CLASS =================
    def add_column_if_not_exists(self, table, column, col_type):
        cursor = self.conn.cursor()

        cursor.execute(f"PRAGMA table_info({table})")
        columns = [col[1] for col in cursor.fetchall()]

        if column not in columns:
            cursor.execute(f"""
                ALTER TABLE {table}
                ADD COLUMN {column} {col_type}
            """)
    # ==================================================
    # CREATE TABLES
    # ==================================================
    def create_tables(self):

        cursor = self.conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullname TEXT NOT NULL,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            role TEXT DEFAULT 'Khách hàng',
            is_locked INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            author TEXT NOT NULL,
            publisher TEXT NOT NULL,
            price REAL NOT NULL,
            rental_price REAL NOT NULL,
            quantity INTEGER NOT NULL,
            cover TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            total REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS sale_details(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sale_id INTEGER,
            book_id INTEGER,
            quantity INTEGER,
            price REAL,
            FOREIGN KEY(sale_id) REFERENCES sales(id),
            FOREIGN KEY(book_id) REFERENCES books(id)
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS rentals(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            rent_date DATE,
            return_date DATE,
            status TEXT DEFAULT 'Chưa trả',
            total REAL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS rental_details(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rental_id INTEGER,
            book_id INTEGER,
            quantity INTEGER,
            price REAL,
            FOREIGN KEY(rental_id) REFERENCES rentals(id),
            FOREIGN KEY(book_id) REFERENCES books(id)
        )
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS promotions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE,
            discount_type TEXT,      
            discount_value REAL,
            min_order REAL DEFAULT 0,
            expiry_date TEXT,
            usage_limit INTEGER DEFAULT 0,
            used_count INTEGER DEFAULT 0,
            is_active INTEGER DEFAULT 1
        )
        """)

        self.add_column_if_not_exists("sales", "payment_method", "TEXT DEFAULT 'CASH'")
        self.add_column_if_not_exists("sales", "promo_code", "TEXT")
        self.add_column_if_not_exists("sales", "discount", "REAL DEFAULT 0")
        self.add_column_if_not_exists("promotions", "discount_type", "TEXT")
        self.add_column_if_not_exists("promotions", "discount_value", "REAL")
        self.add_column_if_not_exists("promotions", "min_order", "REAL DEFAULT 0")
        self.add_column_if_not_exists("promotions", "expiry_date", "TEXT")
        self.add_column_if_not_exists("promotions", "usage_limit", "INTEGER DEFAULT 0")
        self.add_column_if_not_exists("promotions", "used_count", "INTEGER DEFAULT 0")
        self.add_column_if_not_exists("promotions", "is_active", "INTEGER DEFAULT 1")

        self.conn.commit()

    # ==================================================
    # HASH PASSWORD
    # ==================================================
    def hash_password(self, password):
        import hashlib
        return hashlib.sha256(password.encode()).hexdigest()

    # ==================================================
    # ADMIN DEFAULT
    # ==================================================
    def create_default_admin(self):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE role='Quản lý'"
        )

        if not cursor.fetchone():

            hashed = self.hash_password("admin123")

            cursor.execute("""
                INSERT INTO users(
                    fullname,
                    username,
                    password,
                    role
                )
                VALUES (?, ?, ?, ?)
            """, (
                "Administrator",
                "admin",
                hashed,
                "Quản lý"
            ))

            self.conn.commit()
    def get_customers(self, keyword=""):

        cursor = self.conn.cursor()

        if keyword:
            cursor.execute("""
                SELECT * FROM users
                WHERE fullname LIKE ?
                AND role = 'Khách hàng'
            """, (f"%{keyword}%",))
        else:
            cursor.execute("""
                SELECT * FROM users
                WHERE role = 'Khách hàng'
            """)

        return cursor.fetchall()
    
    def update_customer(self, user_id, fullname, phone, email, is_locked):

        cursor = self.conn.cursor()

        cursor.execute("""
            UPDATE users
            SET fullname=?, phone=?, email=?, is_locked=?
            WHERE id=?
        """, (fullname, phone, email, is_locked, user_id))

        self.conn.commit()
        return True, "Cập nhật thành công"
    
    def delete_customer(self, user_id):

        cursor = self.conn.cursor()

        cursor.execute(
            "DELETE FROM users WHERE id = ?",
            (user_id,)
        )

        self.conn.commit()

        return True, "Xóa khách hàng thành công"
    
    def get_sales_by_customer(self, user_id):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT  
                sales.id AS sale_id,
                sales.total,
                sales.payment_method,
                sales.promo_code,
                sales.discount,
                datetime(sales.created_at, '+7 hours') as created_at,
                GROUP_CONCAT(books.title, ', ') AS title,
                SUM(sale_details.quantity) AS quantity
            FROM sales
            JOIN sale_details ON sales.id = sale_details.sale_id
            JOIN books ON sale_details.book_id = books.id
            WHERE sales.user_id=?
            GROUP BY sales.id
            ORDER BY sales.created_at DESC
        """, (user_id,))

        return cursor.fetchall()

   