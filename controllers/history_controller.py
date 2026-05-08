from models.sale_model import SaleModel
from models.rental_model import RentalModel


class HistoryController:
    def __init__(self, db):
        self.db = db

        self.sale_model = SaleModel(db)
        self.rental_model = RentalModel(db)

    # ==========================================
    # SALES HISTORY
    # ==========================================
    def get_sales_history(self, user_id):

        cursor = self.db.conn.cursor()

        cursor.execute("""
            SELECT 
                sales.id,
                GROUP_CONCAT(books.title, ', ') as title,
                SUM(sale_details.quantity) as quantity,
                sales.total,
                sales.discount,
                sales.promo_code,
                sales.payment_method,
                datetime(sales.created_at, '+7 hours') as created_at
            FROM sales
            JOIN sale_details ON sales.id = sale_details.sale_id
            JOIN books ON sale_details.book_id = books.id
            WHERE sales.user_id = ?
            GROUP BY sales.id
            ORDER BY sales.created_at DESC
        """, (user_id,))

        return cursor.fetchall()

    # ==========================================
    # RENTAL HISTORY
    # ==========================================
    def get_rental_history(self, user_id):
        return self.rental_model.get_rentals_by_customer(user_id)