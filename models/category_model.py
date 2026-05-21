class CategoryModel:
    """Model for managing book categories"""

    def __init__(self, db):
        self.db = db

    # =====================================================
    # GET ALL CATEGORIES
    # =====================================================
    def get_all_categories(self):
        cursor = self.db.conn.cursor()
        cursor.execute("SELECT * FROM categories ORDER BY name ASC")
        categories = cursor.fetchall()
        if categories:
            return categories

        # If categories table is empty, derive categories from existing books
        cursor.execute("SELECT DISTINCT category AS name FROM books WHERE category != '' ORDER BY category ASC")
        derived_categories = cursor.fetchall()
        if derived_categories:
            for row in derived_categories:
                try:
                    cursor.execute("INSERT INTO categories(name) VALUES(?)", (row["name"],))
                except Exception:
                    pass
            self.db.conn.commit()
            cursor.execute("SELECT * FROM categories ORDER BY name ASC")
            return cursor.fetchall()

        return []

    # =====================================================
    # ADD CATEGORY
    # =====================================================
    def add_category(self, name):
        try:
            cursor = self.db.conn.cursor()
            
            # Check if category already exists
            cursor.execute("SELECT id FROM categories WHERE name = ?", (name,))
            if cursor.fetchone():
                return False, "Danh mục này đã tồn tại"
            
            cursor.execute("""
                INSERT INTO categories(name)
                VALUES(?)
            """, (name,))
            
            self.db.conn.commit()
            return True, "Thêm danh mục thành công"
            
        except Exception as e:
            return False, str(e)

    # =====================================================
    # UPDATE CATEGORY
    # =====================================================
    def update_category(self, category_id, name):
        try:
            cursor = self.db.conn.cursor()
            
            # Get the old category name for book updates
            cursor.execute("SELECT name FROM categories WHERE id = ?", (category_id,))
            row = cursor.fetchone()
            if not row:
                return False, "Danh mục không tồn tại"
            old_name = row["name"]
            
            # Check if category already exists
            cursor.execute(
                "SELECT id FROM categories WHERE name = ? AND id != ?",
                (name, category_id)
            )
            if cursor.fetchone():
                return False, "Tên danh mục này đã tồn tại"
            
            cursor.execute("""
                UPDATE categories SET name = ? WHERE id = ?
            """, (name, category_id))
            
            # Keep book categories in sync if a category name changes
            cursor.execute(
                "UPDATE books SET category = ? WHERE category = ?",
                (name, old_name)
            )
            
            self.db.conn.commit()
            return True, "Cập nhật danh mục thành công"
            
        except Exception as e:
            return False, str(e)

    # =====================================================
    # DELETE CATEGORY
    # =====================================================
    def delete_category(self, category_id):
        try:
            cursor = self.db.conn.cursor()
            
            # Get the category name first
            cursor.execute("SELECT name FROM categories WHERE id = ?", (category_id,))
            category = cursor.fetchone()
            if not category:
                return False, "Danh mục không tồn tại"
            
            category_name = category["name"]
            
            # Check if category is used by any books
            cursor.execute(
                "SELECT COUNT(*) FROM books WHERE category = ?",
                (category_name,)
            )
            count = cursor.fetchone()[0]
            
            if count > 0:
                return False, f"Không thể xóa! Danh mục này đang được sử dụng bởi {count} sách"
            
            cursor.execute("DELETE FROM categories WHERE id = ?", (category_id,))
            self.db.conn.commit()
            return True, "Xóa danh mục thành công"
            
        except Exception as e:
            return False, str(e)

    # =====================================================
    # GET CATEGORY BY ID
    # =====================================================
    def get_category(self, category_id):
        cursor = self.db.conn.cursor()
        cursor.execute("SELECT * FROM categories WHERE id = ?", (category_id,))
        return cursor.fetchone()
