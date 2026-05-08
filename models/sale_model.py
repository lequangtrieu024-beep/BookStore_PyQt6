class SaleModel:

    def __init__(self, db):
        self.db = db

    def create_sale(self, user_id, items, payment_method, promo_code=None, discount_amount=0):

            cursor = self.db.conn.cursor()
            total = 0

            # ================== TÍNH TỔNG ==================
            for book_id, quantity in items:

                cursor.execute(
                    "SELECT * FROM books WHERE id=?",
                    (book_id,)
                )
                book = cursor.fetchone()

                if not book:
                    return False, "Sách không tồn tại"

                if book["quantity"] < quantity:
                    return False, f"Sách {book['title']} không đủ số lượng"

                total += book["price"] * quantity

            # ================== TRỪ GIẢM GIÁ ==================
            final_total = total - discount_amount

            if final_total < 0:
                final_total = 0

            # ================== INSERT SALE ==================
            cursor.execute("""
                INSERT INTO sales(user_id, total, payment_method, promo_code, discount)
                VALUES (?, ?, ?, ?, ?)
            """, (
                user_id,
                final_total,
                payment_method,
                promo_code,
                discount_amount
            ))

            sale_id = cursor.lastrowid

            # ================== CHI TIẾT + TRỪ KHO ==================
            for book_id, quantity in items:

                cursor.execute(
                    "SELECT * FROM books WHERE id=?",
                    (book_id,)
                )
                book = cursor.fetchone()

                cursor.execute("""
                    INSERT INTO sale_details(sale_id, book_id, quantity, price)
                    VALUES (?, ?, ?, ?)
                """, (
                    sale_id,
                    book_id,
                    quantity,
                    book["price"]
                ))

                cursor.execute("""
                    UPDATE books
                    SET quantity = quantity - ?
                    WHERE id=?
                """, (
                    quantity,
                    book_id
                ))

            self.db.conn.commit()

            return True, "Mua thành công"
    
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