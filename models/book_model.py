class BookModel:

    def __init__(self, db):

        self.db = db

    # =====================================================
    # GET ALL BOOKS
    # =====================================================

    def get_all_books(self):

        cursor = self.db.conn.cursor()

        cursor.execute("SELECT * FROM books")

        return cursor.fetchall()

    # =====================================================
    # SEARCH BOOKS
    # =====================================================

    def search_books(self, keyword):

        cursor = self.db.conn.cursor()

        cursor.execute("""
            SELECT * FROM books
            WHERE
                title LIKE ?
                OR author LIKE ?
                OR category LIKE ?
        """, (
            f"%{keyword}%",
            f"%{keyword}%",
            f"%{keyword}%"
        ))

        return cursor.fetchall()

    # =====================================================
    # ADD BOOK
    # =====================================================

    def add_book(
        self,
        title,
        category,
        author,
        publisher,
        price,
        rental_price,
        quantity
    ):

        try:

            cursor = self.db.conn.cursor()

            cursor.execute("""
                INSERT INTO books(
                    title,
                    category,
                    author,
                    publisher,
                    price,
                    rental_price,
                    quantity
                )
                VALUES(?, ?, ?, ?, ?, ?, ?)
            """, (
                title,
                category,
                author,
                publisher,
                price,
                rental_price,
                quantity
            ))

            self.db.conn.commit()

            return True, "Thêm sách thành công"

        except Exception as e:
            return False, str(e)

    # =====================================================
    # UPDATE BOOK
    # =====================================================

    def update_book(
        self,
        book_id,
        title,
        category,
        author,
        publisher,
        price,
        rental_price,
        quantity
    ):

        try:

            cursor = self.db.conn.cursor()

            cursor.execute("""
                UPDATE books
                SET
                    title=?,
                    category=?,
                    author=?,
                    publisher=?,
                    price=?,
                    rental_price=?,
                    quantity=?
                WHERE id=?
            """, (
                title,
                category,
                author,
                publisher,
                price,
                rental_price,
                quantity,
                book_id
            ))

            self.db.conn.commit()

            return True, "Cập nhật thành công"

        except Exception as e:
            return False, str(e)

    # =====================================================
    # DELETE BOOK
    # =====================================================

    def delete_book(self, book_id):

        try:

            cursor = self.db.conn.cursor()
            cursor.execute("""
                DELETE FROM books
                WHERE id=?
            """, (book_id,))

            self.db.conn.commit()

            return True, "Xóa thành công"

        except Exception as e:
            return False, str(e)