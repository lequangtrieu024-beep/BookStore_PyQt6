from models.user_model import UserModel
from models.book_model import BookModel
from models.rental_model import RentalModel
from models.sale_model import SaleModel


class StaffController:

    def __init__(self, window, user, login_window):

        self.window = window
        self.user = user
        self.login_window = login_window
        self.db = window.db

        self.user_model = UserModel(self.db)
        self.book_model = BookModel(self.db)
        self.rental_model = RentalModel(self.db)
        self.sale_model = SaleModel(self.db)

    # ================= CUSTOMERS =================

    def get_customers(self, keyword=""):
        return self.user_model.search_customers(keyword)

    def get_sales(self, start_date=None, end_date=None, customer_id=None):
        return self.db.get_sales(start_date, end_date, customer_id)

    def get_sale(self, sale_id):
        return self.db.get_sale(sale_id)

    def get_sale_details(self, sale_id):
        return self.db.get_sale_details(sale_id)

    def get_books(self, keyword=""):
        if keyword:
            return self.book_model.search_books(keyword)
        return self.book_model.get_all_books()

    def add_book(self, title, category, author, publisher, price, rental_price, quantity, year=None):
        return self.book_model.add_book(
            title,
            category,
            author,
            publisher,
            price,
            rental_price,
            quantity,
            year
        )

    def update_book(self, book_id, title, category, author, publisher, price, rental_price, quantity, year=None):
        return self.book_model.update_book(
            book_id,
            title,
            category,
            author,
            publisher,
            price,
            rental_price,
            quantity,
            year
        )

    def delete_book(self, book_id):
        return self.book_model.delete_book(book_id)

    def delete_customer(self, user_id):
        self.user_model.delete_customer(user_id)
        return True, "Xóa khách hàng thành công"

    def add_customer(self, fullname, phone, email, address="", birthday="", gender="", note=""):
        return self.db.add_customer(fullname, phone, email, address, birthday, gender, note)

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
        return self.db.update_customer(user_id, fullname, phone, email, is_locked, address, birthday, gender, note)

    def toggle_customer_lock(self, user_id, is_locked):
        self.user_model.toggle_lock(user_id, is_locked)
        return True, "Cập nhật trạng thái thành công"

    def get_customer(self, user_id):
        cursor = self.db.conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id=?", (user_id,))
        return cursor.fetchone()

    def get_book(self, book_id):
        cursor = self.db.conn.cursor()
        cursor.execute("SELECT * FROM books WHERE id=?", (book_id,))
        return cursor.fetchone()

    def create_sale(self, user_id, items, payment_method="CASH", promo_code=None, discount=0):
        return self.sale_model.create_sale(user_id, items, payment_method, promo_code, discount)

    def create_rental(self, user_id, items, days):
        return self.rental_model.create_rental(user_id, items, days)

    def get_rentals(self, customer_id=None):
        return self.rental_model.get_rentals(customer_id)

    def calculate_rental_fine(self, rent_date, days):
        return self.rental_model.calculate_fine(rent_date, days)

    def return_rental(self, rental_id):
        return self.rental_model.return_rental(rental_id)

    def get_revenue_statistics(self, start_date=None, end_date=None, period="day"):
        """
        Get revenue statistics for sales and rentals within date range
        period: "day", "month", or "year"
        Returns: {
            "sales": list of sales data,
            "rentals": list of rentals data,
            "total_sales_count": int,
            "total_sales_revenue": float,
            "total_rental_revenue": float,
            "total_revenue": float
        }
        """
        from datetime import datetime, date as date_class
        
        cursor = self.db.conn.cursor()
        
        # Determine date format and grouping based on period
        if period == "Doanh thu theo tháng":
            date_format = "strftime('%Y-%m', datetime(sales.created_at, '+7 hours'))"
            date_display = "strftime('%Y-%m', datetime(sales.created_at, '+7 hours'))"
            group_by = "strftime('%Y-%m', datetime(sales.created_at, '+7 hours'))"
        elif period == "Doanh thu theo năm":
            date_format = "strftime('%Y', datetime(sales.created_at, '+7 hours'))"
            date_display = "strftime('%Y', datetime(sales.created_at, '+7 hours'))"
            group_by = "strftime('%Y', datetime(sales.created_at, '+7 hours'))"
        else:  # day
            date_format = "DATE(datetime(sales.created_at, '+7 hours'))"
            date_display = "DATE(datetime(sales.created_at, '+7 hours'))"
            group_by = "DATE(datetime(sales.created_at, '+7 hours'))"
        
        # Get sales data
        sales_query = f"""
            SELECT 
                {date_display} as date,
                COUNT(DISTINCT sales.id) as bill_count,
                SUM(sales.total) as revenue
            FROM sales
            WHERE 1=1
        """
        sales_params = []
        
        if start_date:
            sales_query += f" AND {date_format} >= ?"
            sales_params.append(start_date)
        if end_date:
            sales_query += f" AND {date_format} <= ?"
            sales_params.append(end_date)
        
        sales_query += f" GROUP BY {group_by} ORDER BY date DESC"
        
        cursor.execute(sales_query, sales_params)
        sales_data = cursor.fetchall()
        
        # Get rentals data (count completed rentals for revenue)
        if period == "Doanh thu theo tháng":
            rental_date_format = "strftime('%Y-%m', datetime(return_date, '+7 hours'))"
            rental_group_by = "strftime('%Y-%m', datetime(return_date, '+7 hours'))"
        elif period == "Doanh thu theo năm":
            rental_date_format = "strftime('%Y', datetime(return_date, '+7 hours'))"
            rental_group_by = "strftime('%Y', datetime(return_date, '+7 hours'))"
        else:  # day
            rental_date_format = "DATE(datetime(return_date, '+7 hours'))"
            rental_group_by = "DATE(datetime(return_date, '+7 hours'))"
        
        rentals_query = f"""
            SELECT 
                {rental_date_format} as date,
                COUNT(*) as rental_count,
                SUM(total) as revenue
            FROM rentals
            WHERE status = 'Đã trả'
        """
        rentals_params = []
        
        if start_date:
            rentals_query += f" AND {rental_date_format} >= ?"
            rentals_params.append(start_date)
        if end_date:
            rentals_query += f" AND {rental_date_format} <= ?"
            rentals_params.append(end_date)
        
        rentals_query += f" GROUP BY {rental_group_by} ORDER BY date DESC"
        
        cursor.execute(rentals_query, rentals_params)
        rentals_data = cursor.fetchall()
        
        # Calculate totals
        total_sales_count = sum(row["bill_count"] for row in sales_data) if sales_data else 0
        total_sales_revenue = sum(row["revenue"] for row in sales_data if row["revenue"]) if sales_data else 0
        total_rental_revenue = sum(row["revenue"] for row in rentals_data if row["revenue"]) if rentals_data else 0
        total_revenue = total_sales_revenue + total_rental_revenue
        
        return {
            "sales": sales_data,
            "rentals": rentals_data,
            "total_sales_count": int(total_sales_count),
            "total_sales_revenue": float(total_sales_revenue) if total_sales_revenue else 0.0,
            "total_rental_revenue": float(total_rental_revenue) if total_rental_revenue else 0.0,
            "total_revenue": float(total_revenue) if total_revenue else 0.0
        }
