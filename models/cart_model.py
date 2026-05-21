class CartModel:
    def __init__(self, db):
        self.db = db

    def get_cart(self, user_id, cart_type):
        query = """
        SELECT * FROM cart
        WHERE user_id = ? AND type = ?
        """
        return self.db.fetch_all(query, (user_id, cart_type))

    def add_item(self, user_id, item, cart_type):
        query = """
        INSERT INTO cart(user_id, book_id, title, quantity, price, type, rent_days)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        self.db.execute(query, (
            user_id,
            item["book_id"],
            item["title"],
            item["quantity"],
            item["price"],
            cart_type,
            item.get("rent_days", 1)
        ))

    def clear_cart(self, user_id, cart_type):
        query = "DELETE FROM cart WHERE user_id=? AND type=?"
        self.db.execute(query, (user_id, cart_type))

    def update_quantity(self, user_id, book_id, cart_type, quantity, rent_days=None):
        if rent_days is None:
            query = """
            UPDATE cart
            SET quantity = quantity + ?
            WHERE user_id=? AND book_id=? AND type=?
            """
            params = (quantity, user_id, book_id, cart_type)
        else:
            query = """
            UPDATE cart
            SET quantity = quantity + ?, rent_days = rent_days + ?
            WHERE user_id=? AND book_id=? AND type=?
            """
            params = (quantity, rent_days, user_id, book_id, cart_type)

        self.db.execute(query, params)