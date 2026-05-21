class SaleModel:

    def __init__(self, db):
        self.db = db

    def create_sale(self, user_id, items, payment_method, promo_code, discount):

        cursor = self.db.conn.cursor()

        try:
            total = 0

            # Tính tổng
            for book_id, quantity in items:
                cursor.execute("SELECT price, quantity FROM books WHERE id=?", (book_id,))
                book = cursor.fetchone()

                if not book:
                    raise Exception("Sách không tồn tại")

                if book["quantity"] < quantity:
                    raise Exception("Không đủ tồn kho")

                total += book["price"] * quantity

            final_total = total - discount
            if final_total < 0:
                final_total = 0

            # 1️⃣ Insert sale có total
            cursor.execute("""
                INSERT INTO sales (user_id, total, payment_method, promo_code, discount)
                VALUES (?, ?, ?, ?, ?)
            """, (user_id, final_total, payment_method, promo_code, discount))

            sale_id = cursor.lastrowid

            # 2️⃣ Insert chi tiết + trừ kho
            for book_id, quantity in items:

                cursor.execute("SELECT price FROM books WHERE id=?", (book_id,))
                book = cursor.fetchone()

                cursor.execute("""
                    INSERT INTO sale_details (sale_id, book_id, quantity, price)
                    VALUES (?, ?, ?, ?)
                """, (sale_id, book_id, quantity, book["price"]))

                cursor.execute("""
                    UPDATE books
                    SET quantity = quantity - ?
                    WHERE id = ?
                """, (quantity, book_id))

            self.db.conn.commit()
            return True, "Thanh toán thành công"

        except Exception as e:
            self.db.conn.rollback()
            return False, str(e)
    
    def get_sales_by_customer(self, user_id):

        cursor = self.db.conn.cursor()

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
            JOIN sale_details 
                ON sales.id = sale_details.sale_id
            JOIN books 
                ON sale_details.book_id = books.id
            WHERE sales.user_id=?
            GROUP BY sales.id
            ORDER BY sales.created_at DESC
        """, (user_id,))

        return cursor.fetchall()