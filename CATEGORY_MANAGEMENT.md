# QUẢN LÝ DANH MỤC THỂ LOẠI - HƯỚNG DẪN

## 🎯 Tính năng mới

### 1. Danh mục thể loại tự động (Auto Category)
- **Trước đây**: Khi thêm/cập nhật sách, phải nhập thể loại bằng tay
- **Bây giờ**: Danh mục thể loại hiển thị sẵn trong dropdown, không cần nhập tay

### 2. Quản lý danh mục trung tâm
- Admin có thể quản lý danh mục thể loại (Thêm/Xóa)
- Danh mục được chia sẻ giữa Admin và Nhân viên
- Danh mục mặc định đã được tạo sẵn:
  - Manga
  - Trình thẩm
  - Hành động
  - Phiêu lưu
  - Hài hước
  - Lãng mạn
  - Viễn tưởng
  - Kinh dị
  - Tâm lý
  - Khác

## 📋 Cách sử dụng

### Cho Admin:

#### Quản lý danh mục (Thêm/Xóa):
1. Nhấn nút **"Quản lý danh mục"** (nếu có trong UI)
2. Hoặc sử dụng phương thức `manage_categories()` từ AdminWindow
3. Các tác vụ:
   - **Thêm**: Nhập tên danh mục mới, nhấn "Thêm"
   - **Xóa**: Chọn danh mục từ bảng, nhấn "Xóa" (không thể xóa nếu danh mục được dùng bởi sách)

#### Thêm/Cập nhật sách:
1. Nhấn "Thêm sách"
2. Điền thông tin: Tên sách, Tác giả, NXB, Giá
3. **Chọn thể loại** từ dropdown (thay vì gõ tay)
4. Nhấn "Thêm" để lưu

### Cho Nhân viên:

#### Thêm/Cập nhật sách:
1. Nhấn "Thêm sách" hoặc "Cập nhật sách"
2. **Chọn thể loại** từ dropdown (không cần gõ tay)
3. Điền thông tin khác
4. Nhấn "Thêm" hoặc "Cập nhật"

## 🔧 Tệp đã thay đổi

### Tệp mới:
- `models/category_model.py` - Mô hình quản lý danh mục

### Tệp đã cập nhật:
- `models/database.py` - Thêm bảng categories, khởi tạo danh mục mặc định
- `controllers/admin_controller.py` - Thêm methods quản lý danh mục
- `views/admin_window.py` - Chuyển txtCategory thành ComboBox, thêm UI quản lý
- `views/staff_window.py` - Cập nhật để tải danh mục vào ComboBox

## 💻 Cấu trúc cơ sở dữ liệu

### Bảng categories:
```sql
CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

## 🔗 API/Phương thức sử dụng trong code

### AdminController:
```python
get_all_categories()        # Lấy tất cả danh mục
add_category(name)          # Thêm danh mục mới
update_category(id, name)   # Cập nhật danh mục
delete_category(id)         # Xóa danh mục
```

### CategoryModel:
```python
get_all_categories()        # Lấy tất cả danh mục
add_category(name)          # Thêm danh mục mới
update_category(id, name)   # Cập nhật danh mục
delete_category(id)         # Xóa danh mục
get_category(id)           # Lấy chi tiết danh mục
```

## ✅ Lợi ích

1. **Giảm lỗi nhập liệu**: Danh mục được chọn từ danh sách, không phải gõ tay
2. **Tiết kiệm thời gian**: Không cần ghi nhớ hay gõ tên danh mục
3. **Thống nhất**: Tất cả sách dùng chung danh mục, dễ quản lý
4. **Linh hoạt**: Admin có thể thêm danh mục mới tùy theo nhu cầu

## 🚀 Khởi động

Khi chạy ứng dụng lần đầu tiên:
1. Database sẽ tự động tạo bảng `categories`
2. 10 danh mục mặc định sẽ được tạo
3. Các ComboBox danh mục sẽ tự động tải danh mục từ database
