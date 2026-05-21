
from datetime import datetime

class PromotionModel:

    def __init__(self, db):
        self.db = db

    # ================= ADMIN =================

    def create_promo(self, code, discount_type,
                     discount_value, min_order,
                     expiry_date, usage_limit):

        cursor = self.db.conn.cursor()

        cursor.execute("""
            INSERT INTO promotions
            (code, discount_type, discount_value,
             min_order, expiry_date, usage_limit)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            code.upper(),
            discount_type,
            discount_value,
            min_order,
            expiry_date,
            usage_limit
        ))

        self.db.conn.commit()
        return True, "Tạo mã thành công"

    def get_all_promos(self):
        cursor = self.db.conn.cursor()
        cursor.execute("SELECT * FROM promotions ORDER BY id DESC")
        return cursor.fetchall()

    def delete_promo(self, promo_id):
        cursor = self.db.conn.cursor()
        cursor.execute("DELETE FROM promotions WHERE id=?", (promo_id,))
        self.db.conn.commit()
        return True, "Đã xóa"

    # ================= CUSTOMER =================

    def validate_promo(self, code, order_total):

        cursor = self.db.conn.cursor()

        cursor.execute("""
            SELECT * FROM promotions
            WHERE code=? AND is_active=1
        """, (code.upper(),))

        promo = cursor.fetchone()

        if not promo:
            return False, "Mã không tồn tại", 0

        # Kiểm tra hết hạn — so sánh date thôi, không tính giờ
        if promo["expiry_date"]:
            expiry = datetime.strptime(promo["expiry_date"], "%Y-%m-%d").date()
            if datetime.now().date() > expiry:  # 👈 .date() cả 2 vế
                return False, "Mã đã hết hạn", 0

        # Kiểm tra số lượt
        if promo["usage_limit"] > 0 and \
        promo["used_count"] >= promo["usage_limit"]:
            return False, "Mã đã hết lượt sử dụng", 0

        # Kiểm tra đơn tối thiểu
        if order_total < promo["min_order"]:
            return False, f"Đơn tối thiểu {promo['min_order']:,.0f} đ", 0

        # Tính tiền giảm
        if promo["discount_type"] == "PERCENT":
            discount_money = order_total * promo["discount_value"] / 100
        else:
            discount_money = promo["discount_value"]

        return True, "Áp dụng thành công", discount_money

    def increase_used_count(self, code):
        cursor = self.db.conn.cursor()
        cursor.execute("""
            UPDATE promotions
            SET used_count = used_count + 1
            WHERE code=?
        """, (code,))
        self.db.conn.commit()