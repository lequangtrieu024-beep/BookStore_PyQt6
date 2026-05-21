from datetime import datetime, timedelta


class RentalModel:

    def __init__(self, db):
        self.db = db
        




    # ================= CREATE RENTAL =================

    def create_rental(self, user_id, items, days):

        cursor = self.db.conn.cursor()

        total = 0

        for item in items:
            if isinstance(item, dict):
                book_id = item.get("book_id")
                quantity = item.get("quantity", 0)
            else:
                book_id, quantity = item

            cursor.execute("SELECT * FROM books WHERE id=?", (book_id,))
            book = cursor.fetchone()

            if not book:
                return False, "Sách không tồn tại"

            if book["quantity"] < quantity:
                return False, f"{book['title']} không đủ số lượng"

            total += book["rental_price"] * quantity * days

        rent_date = datetime.now().date()
        return_date = (datetime.now() + timedelta(days=days)).date()

        cursor.execute("""
            INSERT INTO rentals(user_id, return_days, rent_date, return_date, total, status)
            VALUES (?, ?, ?, ?, ?, 'Chưa trả')
        """, (user_id, days, rent_date, return_date, total))

        rental_id = cursor.lastrowid

        for item in items:
            if isinstance(item, dict):
                book_id = item.get("book_id")
                quantity = item.get("quantity", 0)
            else:
                book_id, quantity = item

            cursor.execute("SELECT * FROM books WHERE id=?", (book_id,))
            book = cursor.fetchone()

            cursor.execute("""
                INSERT INTO rental_details(rental_id, book_id, quantity, price)
                VALUES (?, ?, ?, ?)
            """, (rental_id, book_id, quantity, book["rental_price"]))

            cursor.execute("""
                UPDATE books
                SET quantity = quantity - ?
                WHERE id = ?
            """, (quantity, book_id))

        self.db.conn.commit()

        return True, "Thuê sách thành công"

    # ================= RETURN RENTAL =================

    def return_rental(self, rental_id):

        cursor = self.db.conn.cursor()

        cursor.execute("SELECT * FROM rentals WHERE id=?", (rental_id,))
        rental = cursor.fetchone()

        if not rental:
            return False, "Không tìm thấy đơn thuê"

        if rental["status"] == "Đã trả":
            return False, "Đã trả rồi"

        cursor.execute("""
            SELECT * FROM rental_details WHERE rental_id=?
        """, (rental_id,))

        details = cursor.fetchall()

        for item in details:

            cursor.execute("""
                UPDATE books
                SET quantity = quantity + ?
                WHERE id = ?
            """, (item["quantity"], item["book_id"]))

        cursor.execute("""
            UPDATE rentals
            SET status='Đã trả'
            WHERE id=?
        """, (rental_id,))

        self.db.conn.commit()

        return True, "Trả sách thành công"

    # ================= GET RENTALS =================

    def get_rentals_by_customer(self, user_id):

        cursor = self.db.conn.cursor()

        cursor.execute("""
            SELECT 
                rentals.id AS rental_id,
                GROUP_CONCAT(books.title, ', ') AS book_title,
                SUM(rental_details.quantity) AS quantity,
                SUM(rental_details.quantity * rental_details.price) AS total,
                rentals.rent_date,
                rentals.return_date,
                rentals.return_days,
                rentals.total AS total_price,
                rentals.status
            FROM rentals
            JOIN rental_details ON rentals.id = rental_details.rental_id
            JOIN books ON books.id = rental_details.book_id
            WHERE rentals.user_id=?
            GROUP BY rentals.id
            ORDER BY rentals.id ASC
        """, (user_id,))

        rows = cursor.fetchall()

        result = []
        today = datetime.now().date()

        for rental in rows:

            rental = dict(rental)

            # 👇 Tự động kiểm tra quá hạn
            if rental["status"] == "Chưa trả":

                return_date = datetime.strptime(
                    rental["return_date"], "%Y-%m-%d"
                ).date()

                if today > return_date:
                    rental["status"] = "Quá hạn"

            result.append(rental)

        return result

    def get_rentals(self, customer_id=None):

        cursor = self.db.conn.cursor()

        query = """
            SELECT 
                rentals.id AS rental_id,
                users.fullname AS customer_name,
                GROUP_CONCAT(books.title, ', ') AS book_title,
                SUM(rental_details.quantity) AS quantity,
                SUM(rental_details.quantity * rental_details.price) AS total,
                rentals.rent_date,
                rentals.return_date,
                rentals.return_days,
                rentals.status
            FROM rentals
            JOIN users ON users.id = rentals.user_id
            JOIN rental_details ON rentals.id = rental_details.rental_id
            JOIN books ON books.id = rental_details.book_id
        """

        params = []
        if customer_id is not None:
            query += " WHERE rentals.user_id = ?"
            params.append(customer_id)

        query += " GROUP BY rentals.id ORDER BY rentals.id ASC"
        cursor.execute(query, params)

        rows = cursor.fetchall()

        result = []
        today = datetime.now().date()

        for rental in rows:
            rental = dict(rental)

            if rental["status"] == "Chưa trả":
                return_date = datetime.strptime(
                    rental["return_date"], "%Y-%m-%d"
                ).date()
                if today > return_date:
                    rental["status"] = "Quá hạn"

            result.append(rental)

        return result

    # ================= GET BY ID =================

    def get_rental_by_id(self, rental_id):

        cursor = self.db.conn.cursor()

        cursor.execute("""
            SELECT * FROM rentals WHERE id=?
        """, (rental_id,))

        row = cursor.fetchone()

        if not row:
            return None

        return row

    # ================= FINE =================

    def calculate_fine(self, rent_date, days):

        if isinstance(rent_date, str):
            rent_date = datetime.strptime(rent_date, "%Y-%m-%d")

        due_date = rent_date + timedelta(days=days)

        now = datetime.now()

        if now > due_date:
            return (now - due_date).days * 5000

        return 0

    # ================= RETURN WITH FINE =================

    def return_rental_with_fine(self, rental_id):

        cursor = self.db.conn.cursor()

        rental = self.get_rental_by_id(rental_id)

        if not rental:
            return False, {"fine": 0}

        # Nếu đã trả rồi
        if rental["status"] == "Đã trả":
            return False, {"fine": 0}

        # Tính tiền phạt dựa vào return_date
        return_date = datetime.strptime(rental["return_date"], "%Y-%m-%d")
        now = datetime.now()

        fine = 0
        if now.date() > return_date.date():
            late_days = (now.date() - return_date.date()).days
            fine = late_days * 5000

        cursor.execute("""
            UPDATE rentals
            SET status='Đã trả'
            WHERE id=?
        """, (rental_id,))

        self.db.conn.commit()

        return True, {"fine": fine}
    


    def has_unreturned_book(self, book_id):
        cursor = self.db.conn.cursor()

        cursor.execute("""
            SELECT 1
            FROM rental_details rd
            JOIN rentals r ON rd.rental_id = r.id
            WHERE rd.book_id = ?
            AND r.status IN ('Chưa trả', 'Quá hạn')
            LIMIT 1
        """, (book_id,))

        return cursor.fetchone() is not None
    
    def return_book(self, rental_id):
        conn = self.db.conn
        cursor = conn.cursor()

        # kiểm tra rental
        cursor.execute("""
            SELECT * FROM rentals WHERE id = ?
        """, (rental_id,))

        rental = cursor.fetchone()
        if not rental:
            return False

        if rental["status"] == "Đã trả":
            return False

        # lấy chi tiết sách
        cursor.execute("""
            SELECT * FROM rental_details WHERE rental_id = ?
        """, (rental_id,))

        details = cursor.fetchall()

        # cộng lại tồn kho
        for item in details:
            cursor.execute("""
                UPDATE books
                SET quantity = quantity + ?
                WHERE id = ?
            """, (item["quantity"], item["book_id"]))

        # cập nhật trạng thái
        cursor.execute("""
            UPDATE rentals
            SET status = 'Đã trả',
                return_date = DATE('now')
            WHERE id = ?
        """, (rental_id,))

        conn.commit()
        return True