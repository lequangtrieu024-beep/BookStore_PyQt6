import hashlib
import sqlite3
import time


class Database:
    def __init__(self):
        self.conn = sqlite3.connect("bookstore.db")
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()

        self.create_tables()
        self.create_default_admin()

        

    # ==================================================
    # HELPER
    # ==================================================
    def add_column_if_not_exists(self, table, column, col_type):
        cursor = self.conn.cursor()
        cursor.execute(f"PRAGMA table_info({table})")
        columns = [col[1] for col in cursor.fetchall()]
        if column not in columns:
            cursor.execute(f"ALTER TABLE {table} ADD COLUMN {column} {col_type}")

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
        )""")

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            author TEXT NOT NULL,
            publisher TEXT NOT NULL,
            price REAL NOT NULL,
            rental_price REAL NOT NULL,
            quantity INTEGER NOT NULL DEFAULT 0,
            cover TEXT,
            year INTEGER
        )""")

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            total REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )""")

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS sale_details(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sale_id INTEGER,
            book_id INTEGER,
            quantity INTEGER,
            price REAL,
            FOREIGN KEY(sale_id) REFERENCES sales(id),
            FOREIGN KEY(book_id) REFERENCES books(id)
        )""")

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS rentals(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            rent_date DATE,
            return_date DATE,
            return_days INTEGER,
            status TEXT DEFAULT 'Chưa trả',
            total REAL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )""")

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS rental_details(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rental_id INTEGER,
            book_id INTEGER,
            quantity INTEGER,
            price REAL,
            FOREIGN KEY(rental_id) REFERENCES rentals(id),
            FOREIGN KEY(book_id) REFERENCES books(id)
        )""")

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
        )""")

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS cart(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            type TEXT,
            book_id INTEGER,
            title TEXT,
            quantity INTEGER,
            price REAL,
            rent_days INTEGER
        )""")

        # ── SUPPLIER TABLES ──────────────────────────────
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS suppliers(
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            name       TEXT NOT NULL,
            phone      TEXT,
            email      TEXT,
            address    TEXT,
            products   TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )""")

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS import_history(
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            supplier_id INTEGER NOT NULL,
            book_id     INTEGER NOT NULL,
            quantity    INTEGER NOT NULL,
            import_price REAL NOT NULL,
            imported_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(supplier_id) REFERENCES suppliers(id),
            FOREIGN KEY(book_id)     REFERENCES books(id)
        )""")

        # alter-add nếu cột chưa có
        self.add_column_if_not_exists("books", "year", "INTEGER")
        self.add_column_if_not_exists("sales", "payment_method", "TEXT DEFAULT 'CASH'")
        self.add_column_if_not_exists("sales", "promo_code",     "TEXT")
        self.add_column_if_not_exists("sales", "discount",       "REAL DEFAULT 0")
        self.add_column_if_not_exists("promotions", "discount_type",  "TEXT")
        self.add_column_if_not_exists("promotions", "discount_value", "REAL")
        self.add_column_if_not_exists("promotions", "min_order",      "REAL DEFAULT 0")
        self.add_column_if_not_exists("promotions", "expiry_date",    "TEXT")
        self.add_column_if_not_exists("promotions", "usage_limit",    "INTEGER DEFAULT 0")
        self.add_column_if_not_exists("promotions", "used_count",     "INTEGER DEFAULT 0")
        self.add_column_if_not_exists("promotions", "is_active",      "INTEGER DEFAULT 1")

        # Tương thích DB cũ: bảng import_history có thể dùng 'price' hoặc 'import_price'
        # Thêm cả 2 cột nếu thiếu để không lỗi NOT NULL
        self.add_column_if_not_exists("import_history", "import_price", "REAL DEFAULT 0")
        self.add_column_if_not_exists("import_history", "price", "REAL DEFAULT 0")

        self.add_column_if_not_exists("users", "address", "TEXT")
        self.add_column_if_not_exists("users", "birthday", "TEXT")
        self.add_column_if_not_exists("users", "gender", "TEXT")
        self.add_column_if_not_exists("users", "note", "TEXT")
        self.add_column_if_not_exists("users", "salary", "REAL DEFAULT 0")
        self.add_column_if_not_exists("users", "password_plain", "TEXT")
        self.add_column_if_not_exists("users", "avatar_path", "TEXT")

        # Add default categories if none exist
        cursor.execute("SELECT COUNT(*) FROM categories")
        if cursor.fetchone()[0] == 0:
            default_categories = [
                "Manga",
                "Trình thẩm",
                "Hành động",
                "Phiêu lưu",
                "Hài hước",
                "Lãng mạn",
                "Viễn tưởng",
                "Kinh dị",
                "Tâm lý",
                "Khác"
            ]
            for cat in default_categories:
                cursor.execute("INSERT INTO categories(name) VALUES(?)", (cat,))

        self.conn.commit()

    # ==================================================
    # UTILS
    # ==================================================
    def is_book_rented(self, book_id):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT COUNT(*) FROM rental_details
            JOIN rentals ON rental_details.rental_id = rentals.id
            WHERE rental_details.book_id = ?
              AND rentals.status NOT IN ('Đã trả','Hủy')
        """, (book_id,))
        return cursor.fetchone()[0] > 0

    def execute(self, query, params=()):
        self.cursor.execute(query, params)
        self.conn.commit()

    def fetch_all(self, query, params=()):
        self.cursor.execute(query, params)
        return self.cursor.fetchall()

    def fetch_one(self, query, params=()):
        self.cursor.execute(query, params)
        return self.cursor.fetchone()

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
        cursor.execute("SELECT * FROM users WHERE role='Quản lý'")
        if not cursor.fetchone():
            hashed = self.hash_password("admin123")
            cursor.execute("""
                INSERT INTO users(fullname, username, password, password_plain, role)
                VALUES (?, ?, ?, ?, ?)
            """, ("Administrator", "admin", hashed, "admin123", "Quản lý"))
            self.conn.commit()

        # Create default staff account
        cursor.execute("SELECT * FROM users WHERE username='cong'")
        if not cursor.fetchone():
            hashed_staff = self.hash_password("123123")
            cursor.execute("""
                INSERT INTO users(fullname, username, password, password_plain, role)
                VALUES (?, ?, ?, ?, ?)
            """, ("Nhân viên Công", "cong", hashed_staff, "123123", "Nhân viên"))
            self.conn.commit()

    # ==================================================
    # CUSTOMERS
    # ==================================================
    def get_customers(self, keyword=""):
        cursor = self.conn.cursor()
        if keyword:
            pattern = f"%{keyword}%"
            cursor.execute("""
                SELECT * FROM users
                WHERE role = 'Khách hàng'
                  AND (
                      fullname LIKE ?
                      OR username LIKE ?
                      OR phone LIKE ?
                      OR email LIKE ?
                      OR address LIKE ?
                  )
            """, (pattern, pattern, pattern, pattern, pattern))
        else:
            cursor.execute("SELECT * FROM users WHERE role = 'Khách hàng'")
        return cursor.fetchall()

    def update_customer(
        self,
        user_id,
        fullname,
        phone,
        email,
        is_locked,
        address=None,
        birthday=None,
        gender=None,
        note=None,
    ):
        cursor = self.conn.cursor()
        if address is None or birthday is None or gender is None or note is None:
            cursor.execute("SELECT address, birthday, gender, note FROM users WHERE id=?", (user_id,))
            row = cursor.fetchone()
            if row:
                address = address if address is not None else row["address"]
                birthday = birthday if birthday is not None else row["birthday"]
                gender = gender if gender is not None else row["gender"]
                note = note if note is not None else row["note"]

        cursor.execute("""
            UPDATE users
            SET fullname=?, phone=?, email=?, is_locked=?, address=?, birthday=?, gender=?, note=?
            WHERE id=?
        """, (fullname, phone, email, is_locked, address, birthday, gender, note, user_id))
        self.conn.commit()
        return True, "Cập nhật thành công"

    def add_customer(
        self,
        fullname,
        phone,
        email,
        address="",
        birthday="",
        gender="",
        note="",
    ):
        username = f"kh{int(time.time())}{int(time.time_ns()) % 1000}"
        password = hashlib.sha256("123456".encode()).hexdigest()
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO users(fullname, username, password, phone, email, role, address, birthday, gender, note)
            VALUES (?, ?, ?, ?, ?, 'Khách hàng', ?, ?, ?, ?)
        """, (fullname, username, password, phone, email, address, birthday, gender, note))
        self.conn.commit()
        return True, "Thêm khách hàng thành công"

    def add_staff(
        self,
        fullname,
        username,
        password,
        phone="",
        email="",
        salary=0,
        role="Nhân viên",
        is_locked=0,
    ):
        try:
            cursor = self.conn.cursor()
            hashed = self.hash_password(password)
            cursor.execute("""
                INSERT INTO users(fullname, username, password, password_plain, phone, email, role, is_locked, salary)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (fullname, username, hashed, password, phone, email, role, is_locked, salary))
            self.conn.commit()
            return True, "Thêm nhân viên thành công"
        except sqlite3.IntegrityError:
            return False, "Username đã tồn tại"
        except Exception as e:
            return False, str(e)

    def get_staff(self, keyword=""):
        cursor = self.conn.cursor()
        if keyword:
            cursor.execute("""
                SELECT * FROM users
                WHERE role='Nhân viên' AND fullname LIKE ?
                ORDER BY created_at DESC
            """, (f"%{keyword}%",))
        else:
            cursor.execute("SELECT * FROM users WHERE role='Nhân viên' ORDER BY created_at DESC")
        return cursor.fetchall()

    def get_user_by_id(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        return cursor.fetchone()

    def delete_user(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        self.conn.commit()
        return True, "Xóa nhân viên thành công"

    def update_user_lock(self, user_id, is_locked):
        cursor = self.conn.cursor()
        cursor.execute("""
            UPDATE users
            SET is_locked = ?
            WHERE id = ?
        """, (is_locked, user_id))
        self.conn.commit()
        return True, "Cập nhật trạng thái thành công"

    def update_staff(self, user_id, fullname, phone, email, is_locked, salary=None, password=None, avatar_path=None):
        cursor = self.conn.cursor()
        if password and avatar_path is not None:
            hashed = self.hash_password(password)
            cursor.execute("""
                UPDATE users
                SET fullname = ?, phone = ?, email = ?, is_locked = ?, salary = ?, password = ?, password_plain = ?, avatar_path = ?
                WHERE id = ?
            """, (fullname, phone, email, is_locked, salary, hashed, password, avatar_path, user_id))
        elif password:
            hashed = self.hash_password(password)
            cursor.execute("""
                UPDATE users
                SET fullname = ?, phone = ?, email = ?, is_locked = ?, salary = ?, password = ?, password_plain = ?
                WHERE id = ?
            """, (fullname, phone, email, is_locked, salary, hashed, password, user_id))
        elif avatar_path is not None:
            cursor.execute("""
                UPDATE users
                SET fullname = ?, phone = ?, email = ?, is_locked = ?, salary = ?, avatar_path = ?
                WHERE id = ?
            """, (fullname, phone, email, is_locked, salary, avatar_path, user_id))
        else:
            cursor.execute("""
                UPDATE users
                SET fullname = ?, phone = ?, email = ?, is_locked = ?, salary = ?
                WHERE id = ?
            """, (fullname, phone, email, is_locked, salary, user_id))
        self.conn.commit()
        return True, "Cập nhật nhân viên thành công"

    def delete_customer(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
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

    def get_sales(self, start_date=None, end_date=None, customer_id=None):
        cursor = self.conn.cursor()
        query = """
            SELECT
                sales.id AS sale_id,
                datetime(sales.created_at, '+7 hours') AS created_at,
                sales.total,
                users.fullname AS customer_name
            FROM sales
            LEFT JOIN users ON sales.user_id = users.id
        """
        conditions = []
        params = []

        if start_date:
            conditions.append("date(datetime(sales.created_at, '+7 hours')) >= ?")
            params.append(start_date)
        if end_date:
            conditions.append("date(datetime(sales.created_at, '+7 hours')) <= ?")
            params.append(end_date)
        if customer_id is not None:
            try:
                customer_int = int(customer_id)
                conditions.append("sales.user_id = ?")
                params.append(customer_int)
            except (TypeError, ValueError):
                pass

        if conditions:
            query += " WHERE " + " AND ".join(conditions)

        query += " ORDER BY sales.id ASC"
        cursor.execute(query, params)
        return cursor.fetchall()

    def get_sale_details(self, sale_id):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT
                sale_details.id,
                sale_details.sale_id,
                sale_details.book_id,
                books.title AS book_title,
                sale_details.quantity,
                sale_details.price,
                sale_details.quantity * sale_details.price AS total_price
            FROM sale_details
            JOIN books ON sale_details.book_id = books.id
            WHERE sale_details.sale_id = ?
        """, (sale_id,))
        return cursor.fetchall()

    def get_sale(self, sale_id):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT
                sales.id AS sale_id,
                datetime(sales.created_at, '+7 hours') AS created_at,
                sales.total,
                users.fullname AS customer_name,
                users.phone AS customer_phone,
                users.address AS customer_address
            FROM sales
            LEFT JOIN users ON sales.user_id = users.id
            WHERE sales.id = ?
        """, (sale_id,))
        return cursor.fetchone()

    # ==================================================
    # SUPPLIERS
    # ==================================================
    def get_suppliers(self, keyword=""):
        self.cursor.execute("""
            SELECT id, name, phone, email, address, products
            FROM   suppliers
            WHERE  LOWER(name) LIKE ?
            ORDER  BY name
        """, (f"%{keyword}%",))
        rows = self.cursor.fetchall()
        return [dict(r) for r in rows]

    def add_supplier(self, name, phone, email, address, products):
        if not name:
            return False, "Tên nhà cung cấp không được để trống!"
        try:
            self.cursor.execute("""
                INSERT INTO suppliers(name, phone, email, address, products)
                VALUES (?, ?, ?, ?, ?)
            """, (name, phone, email, address, products))
            self.conn.commit()
            return True, "Thêm nhà cung cấp thành công!"
        except Exception as e:
            return False, str(e)

    def update_supplier(self, supplier_id, name, phone, email, address, products):
        if not name:
            return False, "Tên nhà cung cấp không được để trống!"
        try:
            self.cursor.execute("""
                UPDATE suppliers SET name=?, phone=?, email=?, address=?, products=?
                WHERE id=?
            """, (name, phone, email, address, products, supplier_id))
            self.conn.commit()
            return True, "Cập nhật thành công!"
        except Exception as e:
            return False, str(e)

    def delete_supplier(self, supplier_id):
        try:
            self.cursor.execute(
                "SELECT COUNT(*) FROM import_history WHERE supplier_id=?",
                (supplier_id,)
            )
            if self.cursor.fetchone()[0] > 0:
                return False, "Nhà cung cấp đã có lịch sử nhập hàng, không thể xóa!"
            self.cursor.execute("DELETE FROM suppliers WHERE id=?", (supplier_id,))
            self.conn.commit()
            return True, "Xóa thành công!"
        except Exception as e:
            return False, str(e)

    # ==================================================
    # IMPORT HÀNG VÀO KHO
    # ==================================================
    def get_all_books_for_import(self):
        """Trả về tất cả sách (dùng để chọn khi nhập hàng)."""
        self.cursor.execute("SELECT id, title, quantity FROM books ORDER BY title")
        return [dict(r) for r in self.cursor.fetchall()]

    def _get_price_col(self):
        """Tự nhận tên cột giá trong import_history."""
        self.cursor.execute("PRAGMA table_info(import_history)")
        cols = [c[1] for c in self.cursor.fetchall()]
        # Ưu tiên import_price, fallback price
        if "import_price" in cols:
            return "import_price"
        return "price"

    def import_books(self, supplier_id, book_id, quantity, import_price):
        if quantity <= 0:
            return False, "Số lượng phải lớn hơn 0!"
        if import_price < 0:
            return False, "Giá nhập không hợp lệ!"
        try:
            price_col = self._get_price_col()
            # Insert vào cả 2 cột để tránh NOT NULL dù DB dùng tên nào
            self.cursor.execute("PRAGMA table_info(import_history)")
            all_cols = [c[1] for c in self.cursor.fetchall()]
            
            if "import_price" in all_cols and "price" in all_cols:
                # DB cũ có cả 2 cột
                self.cursor.execute(
                    "INSERT INTO import_history(supplier_id, book_id, quantity, price, import_price) VALUES (?, ?, ?, ?, ?)",
                    (supplier_id, book_id, quantity, import_price, import_price)
                )
            else:
                self.cursor.execute(
                    f"INSERT INTO import_history(supplier_id, book_id, quantity, {price_col}) VALUES (?, ?, ?, ?)",
                    (supplier_id, book_id, quantity, import_price)
                )
            self.cursor.execute(
                "UPDATE books SET quantity = quantity + ? WHERE id=?",
                (quantity, book_id)
            )
            self.conn.commit()
            return True, f"Nhập {quantity} cuốn thành công! Kho đã được cập nhật."
        except Exception as e:
            return False, str(e)

    def get_import_history(self, supplier_id):
        price_col = self._get_price_col()
        self.cursor.execute(
            f"""SELECT ih.id, b.title AS book_title, ih.quantity,
                   ih.{price_col} AS import_price, ih.imported_at
            FROM import_history ih
            JOIN books b ON b.id = ih.book_id
            WHERE ih.supplier_id = ?
            ORDER BY ih.imported_at DESC""",
            (supplier_id,)
        )
        return [dict(r) for r in self.cursor.fetchall()]