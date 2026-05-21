from PyQt6.QtWidgets import (
    QMainWindow, QMessageBox, QTableWidgetItem, QHeaderView,
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QComboBox, QPushButton, QFormLayout, QTableWidget, QFileDialog
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor, QPalette, QPixmap

from ui.ui_admin import Ui_MainWindow
from views.history_window import HistoryWindow
from models.database import Database
from controllers.admin_controller import AdminController
from controllers.supplier_controller import SupplierController


class AdminWindow(QMainWindow):

    def __init__(self, user, login_window):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.move(200, 0)
        self.ui.lblAvatar.setScaledContents(True)
        self.ui.btnChangeAvatar.clicked.connect(self.change_avatar)

        self.user = user
        self.login_window = login_window
        self.db = Database()
        self.controller = AdminController(self)

        def format_vnd(value):
            try:
                amount = int(float(value))
            except (ValueError, TypeError):
                return ""
            return f"{amount:,}".replace(",", ".")

        def parse_vnd(value):
            text = str(value).strip()
            if not text:
                raise ValueError("Lương phải là số.")
            text = text.replace(" ", "").replace(".", "").replace(",", "")
            if not text.isdigit():
                raise ValueError("Lương phải là số.")
            return int(text)

        self.format_vnd = format_vnd
        self.parse_vnd = parse_vnd


    

        # ================= BOOKS =================
        
        self.ui.tableBooks.setRowCount(0)
        self.ui.tableBooks.setColumnCount(7)

        self.ui.tableBooks.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.ui.tableBooks.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )
    
        self.ui.tableBooks.setHorizontalHeaderLabels([
            "Tên sách", "Thể loại", "Tác giả", "NXB", "Giá bán", "Giá thuê", "Tồn kho"
        ])
        hdr = self.ui.tableBooks.horizontalHeader()
        hdr.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        for col, w in [(1, 120), (2, 150), (3, 120), (4, 100), (5, 100), (6, 80)]:
            self.ui.tableBooks.setColumnWidth(col, w)

        self.ui.txtBookName.setPlaceholderText("Nhập tên sách...")
        # Setup Category ComboBox
        self.ui.txtCategory.clear()
        self.load_categories()
        self.ui.txtAuthor.setPlaceholderText("Nhập tác giả...")
        self.ui.txtPublisher.setPlaceholderText("Nhập nhà xuất bản...")
        self.ui.txtSearchBook.setPlaceholderText("Tìm theo tên sách...")
        self.ui.txtSearchBook.setStyleSheet("""
            QLineEdit {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 6px;
                background: white;
                font-size: 12px;
                color: #2c3e50;
            }
        """)
        palette = QPalette()
        palette.setColor(QPalette.ColorRole.PlaceholderText, QColor(127, 140, 141))
        self.ui.txtSearchBook.setPalette(palette)

        self.ui.btnAddBook.clicked.connect(self.add_book)
        self.ui.btnDeleteBook.clicked.connect(self.delete_book)
        self.ui.btnUpdateBook.clicked.connect(self.update_book)
        self.ui.btnSearchBook.clicked.connect(self.search_book)
        self.ui.btnLogout.clicked.connect(self.logout)
        self.ui.btnLoadDetail.clicked.connect(self.reload_all)
        self.ui.tableBooks.itemSelectionChanged.connect(self.load_selected_book)
        self.ui.btnViewLoad.clicked.connect(self.reload_all)
        self.load_books()
        self.init_category_management()



        # ================= CUSTOMERS =================
        self.ui.tableCustomers.setRowCount(0)
        self.ui.tableCustomers.setColumnCount(7)

        self.ui.tableCustomers.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.ui.tableCustomers.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )
       
        self.ui.tableCustomers.setHorizontalHeaderLabels([
            "Tên đầy đủ", "SĐT", "Địa chỉ", "Ngày sinh", "Giới tính", "Email", "Trạng thái"
        ])
        hdr = self.ui.tableCustomers.horizontalHeader()
        hdr.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        hdr.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        hdr.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        hdr.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        hdr.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        hdr.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)
        hdr.setSectionResizeMode(6, QHeaderView.ResizeMode.Stretch)
        self.ui.tableCustomers.setColumnWidth(0, 90)
        self.ui.tableCustomers.setColumnWidth(2, 110)
        self.ui.tableCustomers.setColumnWidth(4, 90)
        self.ui.tableCustomers.setColumnWidth(5, 90)
        self.ui.txtSearchCustomer.setPlaceholderText("Tìm kiếm")
        self.ui.txtSearchCustomer.setStyleSheet("""
            QLineEdit {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 6px;
                background: white;
                font-size: 12px;
            }
        """)
        palette = QPalette()
        palette.setColor(QPalette.ColorRole.PlaceholderText, QColor(127, 140, 141))
        self.ui.txtSearchCustomer.setPalette(palette)

        self.ui.btnSearchCustomer.clicked.connect(self.search_customer)
        self.ui.btnDeleteCustomer.clicked.connect(self.delete_customer)
        self.ui.btnUpdateCustomer.clicked.connect(self.update_customer)
        self.ui.btnViewHistory.clicked.connect(self.open_history)
        self.ui.btnViewLoad.clicked.connect(self.reload_all)
        self.ui.btnSearchStaff.clicked.connect(self.search_staff)
        self.ui.btnAddStaff.clicked.connect(self.add_staff)
        self.ui.btnEditStaff.clicked.connect(self.edit_staff)
        self.ui.btnLockStaff.clicked.connect(self.lock_staff)
        self.ui.btnDeleteStaff.clicked.connect(self.delete_staff)
        self.ui.btnRefreshStaff.clicked.connect(self.refresh_staff)
        self.ui.tableCustomers.itemSelectionChanged.connect(self.load_selected_customer)
        self.ui.tableStaff.itemSelectionChanged.connect(self.load_selected_staff)

        self.load_customers()
        self.load_staff()

        self.setWindowTitle("Quản lý hệ thống")

        # ================= SUPPLIER TAB =================
        self._init_supplier_tab()

    # =====================================================
    # SUPPLIER TAB
    # =====================================================

    def _init_supplier_tab(self):
        self.supplier_ctrl = SupplierController(self)
        self.ui.tableSuppliers.setColumnCount(5)
        self.ui.tableSuppliers.setRowCount(0)
        self.ui.tableSuppliers.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.ui.tableSuppliers.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )
        
 
        self.ui.tableSuppliers.setHorizontalHeaderLabels([
            "Tên NCC", "SĐT", "Email", "Địa chỉ", "Mặt hàng"
        ])
        hdr = self.ui.tableSuppliers.horizontalHeader()
        hdr.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        hdr.setSectionResizeMode(4, QHeaderView.ResizeMode.Stretch)
        self.ui.tableSuppliers.setColumnWidth(1, 110)
        self.ui.tableSuppliers.setColumnWidth(2, 150)
        self.ui.tableSuppliers.setColumnWidth(3, 160)

        self.ui.txtSearchSupplier.setPlaceholderText("Tìm theo tên NCC...")
        self.ui.txtSearchSupplier.setStyleSheet("""
            QLineEdit {
                padding: 6px;
                border: 1px solid #bdc3c7;
                border-radius: 6px;
                background: white;
                font-size: 12px;
                color: #2c3e50;
            }
        """)
        palette = QPalette()
        palette.setColor(QPalette.ColorRole.PlaceholderText, QColor(127, 140, 141))
        self.ui.txtSearchSupplier.setPalette(palette)
        self.ui.txtSupplierName.setPlaceholderText("Tên nhà cung cấp...")
        self.ui.txtSupplierPhone.setPlaceholderText("Số điện thoại...")
        self.ui.txtSupplierEmail.setPlaceholderText("Email...")
        self.ui.txtSupplierAddress.setPlaceholderText("Địa chỉ...")
        self.ui.txtSupplierProducts.setPlaceholderText("Mặt hàng cung cấp...")

        self.ui.btnSearchSupplier.clicked.connect(self.search_supplier)
        self.ui.btnAddSupplier.clicked.connect(self.add_supplier)
        self.ui.btnUpdateSupplier.clicked.connect(self.update_supplier)
        self.ui.btnDeleteSupplier.clicked.connect(self.delete_supplier)
        self.ui.btnViewImportHistory.clicked.connect(self.view_import_history)
        self.ui.btnClearSupplierForm.clicked.connect(self.reload_all)
        self.ui.tableSuppliers.itemSelectionChanged.connect(self.load_selected_supplier)
    
        self.ui.btnImportStock.clicked.connect(self.import_stock)

        self.load_suppliers()
        self._load_books_combo()

        # ================= STATISTICS TAB =================
        self._init_statistics_tab()

    def _init_statistics_tab(self):
        """Initialize statistics tab UI and connect events"""
        # Setup tableRevenue
        self.ui.tableRevenue.setRowCount(0)
        self.ui.tableRevenue.setColumnCount(5)
        self.ui.tableRevenue.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        self.ui.tableRevenue.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )
        self.ui.tableRevenue.setHorizontalHeaderLabels([
            "Ngày", "Số hóa đơn", "Doanh thu bán", "Doanh thu thuê", "Tổng doanh thu"
        ])
        # Set column widths
        self.ui.tableRevenue.setColumnWidth(0, 100)
        self.ui.tableRevenue.setColumnWidth(1, 120)
        self.ui.tableRevenue.setColumnWidth(2, 150)
        self.ui.tableRevenue.setColumnWidth(3, 150)
        self.ui.tableRevenue.setColumnWidth(4, 150)
        
        # Connect buttons
        self.ui.btnStatistic.clicked.connect(self.load_revenue_data)
        self.ui.btnLoadRevenue.clicked.connect(self.load_revenue_data)

    def load_revenue_data(self):
        """Load revenue data based on selected filters"""
        from datetime import datetime
        
        revenue_type = self.ui.comboRevenueType.currentText()
        date_from = self.ui.dateFrom.date().toPyDate()
        date_to = self.ui.dateTo.date().toPyDate()
        
        try:
            # Get sales data
            query = """
                SELECT 
                    date(datetime(sales.created_at, '+7 hours')) as sale_date,
                    sales.id as sale_id,
                    sales.total as sale_revenue
                FROM sales
                WHERE date(datetime(sales.created_at, '+7 hours')) BETWEEN ? AND ?
            """
            
            cursor = self.db.conn.cursor()
            cursor.execute(query, (str(date_from), str(date_to)))
            sales = cursor.fetchall()
            
            # Get rental data
            query2 = """
                SELECT 
                    date(rentals.rent_date) as rental_date,
                    rentals.id as rental_id,
                    rentals.total as rental_revenue
                FROM rentals
                WHERE date(rentals.rent_date) BETWEEN ? AND ?
            """
            
            cursor.execute(query2, (str(date_from), str(date_to)))
            rentals = cursor.fetchall()
            
            # Combine and organize data
            revenue_dict = {}
            
            for sale in sales:
                date_key = sale[0] if sale[0] else ""
                if date_key not in revenue_dict:
                    revenue_dict[date_key] = {
                        "date": date_key,
                        "sale_count": 0,
                        "sale_revenue": 0,
                        "rental_revenue": 0,
                        "sales": []
                    }
                revenue_dict[date_key]["sale_count"] += 1
                revenue_dict[date_key]["sale_revenue"] += sale[2] or 0
                revenue_dict[date_key]["sales"].append(sale[1])
            
            for rental in rentals:
                date_key = rental[0] if rental[0] else ""
                if date_key not in revenue_dict:
                    revenue_dict[date_key] = {
                        "date": date_key,
                        "sale_count": 0,
                        "sale_revenue": 0,
                        "rental_revenue": 0,
                        "sales": []
                    }
                revenue_dict[date_key]["rental_revenue"] += rental[2] or 0
            
            # Display in table
            self.ui.tableRevenue.setRowCount(0)
            total_bills = 0
            total_sale_revenue = 0
            total_rental_revenue = 0
            
            for idx, (date_key, data) in enumerate(sorted(revenue_dict.items())):
                self.ui.tableRevenue.insertRow(idx)
                
                # Date
                self.ui.tableRevenue.setItem(idx, 0, QTableWidgetItem(data["date"]))
                
                # Number of bills
                sale_count = len(set(data["sales"]))
                self.ui.tableRevenue.setItem(idx, 1, QTableWidgetItem(str(sale_count)))
                total_bills += sale_count
                
                # Sale revenue
                sale_rev = data["sale_revenue"]
                self.ui.tableRevenue.setItem(idx, 2, QTableWidgetItem(f"{sale_rev:,.0f}"))
                total_sale_revenue += sale_rev
                
                # Rental revenue
                rental_rev = data["rental_revenue"]
                self.ui.tableRevenue.setItem(idx, 3, QTableWidgetItem(f"{rental_rev:,.0f}"))
                total_rental_revenue += rental_rev
                
                # Total revenue
                total_rev = sale_rev + rental_rev
                self.ui.tableRevenue.setItem(idx, 4, QTableWidgetItem(f"{total_rev:,.0f}"))
            
            # Update summary labels
            total_revenue = total_sale_revenue + total_rental_revenue
            self.ui.lblTotalBill.setText(f"Tổng số hóa đơn: {total_bills}")
            self.ui.lblSaleRevenue.setText(f"Doanh thu bán: {total_sale_revenue:,.0f} VNĐ")
            self.ui.lblRentRevenue.setText(f"Doanh thu thuê: {total_rental_revenue:,.0f} VNĐ")
            self.ui.lblTotalRevenue.setText(f"Tổng doanh thu: {total_revenue:,.0f} VNĐ")

            self.ui.tableRevenue.resizeRowsToContents()
            self.ui.tableRevenue.scrollToBottom()
            self.plot_revenue_chart(revenue_dict, revenue_type)
            
        except Exception as e:
            QMessageBox.warning(self, "Lỗi", f"Lỗi khi tải dữ liệu thống kê: {str(e)}")

    def plot_revenue_chart(self, revenue_dict, revenue_type):
        """Plot the revenue chart for the selected period and type."""
        from datetime import datetime

        grouped_sale = {}
        grouped_rent = {}
        labels = []
        sale_values = []
        rent_values = []
        
        if revenue_type == "Doanh thu theo tháng":
            for date_key, data in revenue_dict.items():
                if not date_key:
                    continue
                month_key = date_key[:7]
                grouped_sale.setdefault(month_key, 0)
                grouped_rent.setdefault(month_key, 0)
                grouped_sale[month_key] += data["sale_revenue"]
                grouped_rent[month_key] += data["rental_revenue"]
            labels = [datetime.strptime(k, "%Y-%m").strftime("%m/%Y") for k in sorted(grouped_sale)]
            sale_values = [grouped_sale[k] for k in sorted(grouped_sale)]
            rent_values = [grouped_rent[k] for k in sorted(grouped_rent)]

        elif revenue_type == "Doanh thu theo năm":
            for date_key, data in revenue_dict.items():
                if not date_key:
                    continue
                year_key = date_key[:4]
                grouped_sale.setdefault(year_key, 0)
                grouped_rent.setdefault(year_key, 0)
                grouped_sale[year_key] += data["sale_revenue"]
                grouped_rent[year_key] += data["rental_revenue"]
            labels = [year for year in sorted(grouped_sale)]
            sale_values = [grouped_sale[k] for k in sorted(grouped_sale)]
            rent_values = [grouped_rent[k] for k in sorted(grouped_rent)]

        else:
            for date_key, data in sorted(revenue_dict.items()):
                if not date_key:
                    continue
                labels.append(datetime.strptime(date_key, "%Y-%m-%d").strftime("%d/%m"))
                sale_values.append(data["sale_revenue"])
                rent_values.append(data["rental_revenue"])

        if not labels:
            self.ui.figure.clear()
            ax = self.ui.figure.add_subplot(111)
            ax.text(0.5, 0.5, "Không có dữ liệu", ha="center", va="center", fontsize=10)
            self.ui.canvas.draw()
            return

        max_value = max(sale_values + rent_values) if sale_values or rent_values else 1
        self.ui.figure.clear()
        self.ui.figure.set_facecolor("white")
        ax = self.ui.figure.add_subplot(111, facecolor="#f7f9fc")
        x = range(len(labels))

        ax.bar(x, sale_values, color="#4e79a7", width=0.68, label="Doanh thu bán")
        ax.bar(x, rent_values, bottom=sale_values, color="#76c7b7", width=0.68, label="Doanh thu thuê")
        period_label = "ngày" if revenue_type == "Doanh thu theo ngày" else "tháng" if revenue_type == "Doanh thu theo tháng" else "năm"
        ax.set_title(f"Doanh thu theo {period_label} (VNĐ)", fontsize=11, pad=12, color="#2c3e50")
        ax.set_xticks(list(x))
        ax.set_xticklabels(labels, rotation=45, ha="right", fontsize=8)
        ax.set_ylim(0, max_value * 1.2)
        ax.grid(axis='y', color="#e9edf3", linestyle='-', linewidth=0.8)
        ax.set_axisbelow(True)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_color("#d7dfe6")
        ax.spines['bottom'].set_color("#d7dfe6")
        ax.tick_params(axis='y', labelsize=8, colors="#2c3e50")
        ax.tick_params(axis='x', labelsize=8, colors="#2c3e50")
        ax.legend(frameon=False, fontsize=8, loc='upper right')

        if len(labels) > 12:
            step = max(1, len(labels) // 12)
            for idx, label in enumerate(ax.xaxis.get_ticklabels()):
                label.set_visible(idx % step == 0)

        y_ticks = [0, int(max_value * 0.5), int(max_value)]
        ax.set_yticks(y_ticks)
        ax.set_yticklabels(["0", f"{y_ticks[1]:,}", f"{y_ticks[2]:,}"])

        if len(labels) <= 15:
            for xi, total in enumerate([s + r for s, r in zip(sale_values, rent_values)]):
                ax.text(xi, total + max_value * 0.02, f"{int(total):,}", ha='center', va='bottom', fontsize=7, color='#2c3e50')

        self.ui.figure.tight_layout(pad=1.0)
        self.ui.canvas.draw()

    def _load_books_combo(self):
        self.ui.comboImportBook.clear()
        books = self.db.get_all_books_for_import()
        for b in books:
            self.ui.comboImportBook.addItem(
                f"{b['title']}  [tồn: {b['quantity']}]",
                userData=b["id"]
            )

    # ── SUPPLIER CRUD ──────────────────────────────────────────────────────────

    def load_suppliers(self, keyword=""):

        suppliers = self.supplier_ctrl.load_suppliers(keyword)

        self.ui.tableSuppliers.setRowCount(0)

        for row, s in enumerate(suppliers):

            self.ui.tableSuppliers.insertRow(row)

            item = QTableWidgetItem(s["name"])

            item.setData(1000, s["id"])

            item.setToolTip(
                f"{s['name']}\n"
                f"{s['phone']}\n"
                f"{s['email']}"
            )

            self.ui.tableSuppliers.setItem(row, 0, item)

            self.ui.tableSuppliers.setItem(
                row, 1,
                QTableWidgetItem(s["phone"] or "")
            )

            self.ui.tableSuppliers.setItem(
                row, 2,
                QTableWidgetItem(s["email"] or "")
            )

            self.ui.tableSuppliers.setItem(
                row, 3,
                QTableWidgetItem(s["address"] or "")
            )

            self.ui.tableSuppliers.setItem(
                row, 4,
                QTableWidgetItem(s["products"] or "")
            )

    def load_selected_supplier(self):

        row = self.ui.tableSuppliers.currentRow()

        if row < 0:
            return

        self.ui.txtSupplierName.setText(
            self.ui.tableSuppliers.item(row, 0).text()
        )

        self.ui.txtSupplierPhone.setText(
            self.ui.tableSuppliers.item(row, 1).text()
        )

        self.ui.txtSupplierEmail.setText(
            self.ui.tableSuppliers.item(row, 2).text()
        )

        self.ui.txtSupplierAddress.setText(
            self.ui.tableSuppliers.item(row, 3).text()
        )

        self.ui.txtSupplierProducts.setText(
            self.ui.tableSuppliers.item(row, 4).text()
        )

    def search_supplier(self):
        self.load_suppliers(self.ui.txtSearchSupplier.text().strip().lower())

    def add_supplier(self):
        name     = self.ui.txtSupplierName.text().strip()
        phone    = self.ui.txtSupplierPhone.text().strip()
        email    = self.ui.txtSupplierEmail.text().strip()
        address  = self.ui.txtSupplierAddress.text().strip()
        products = self.ui.txtSupplierProducts.text().strip()
        ok, msg = self.supplier_ctrl.add_supplier(name, phone, email, address, products)
        QMessageBox.information(self, "Thông báo", msg)
        if ok:
            self.load_suppliers()
            self.clear_supplier_form()

    def update_supplier(self):
        row = self.ui.tableSuppliers.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn nhà cung cấp!")
            return
        supplier_id = self.ui.tableSuppliers.item(row, 0).data(1000)
        name     = self.ui.txtSupplierName.text().strip()
        phone    = self.ui.txtSupplierPhone.text().strip()
        email    = self.ui.txtSupplierEmail.text().strip()
        address  = self.ui.txtSupplierAddress.text().strip()
        products = self.ui.txtSupplierProducts.text().strip()
        ok, msg = self.supplier_ctrl.update_supplier(
            supplier_id, name, phone, email, address, products
        )
        QMessageBox.information(self, "Thông báo", msg)
        if ok:
            self.load_suppliers()
            self.clear_supplier_form()
            self.ui.tableSuppliers.clearSelection()

    def delete_supplier(self):
        row = self.ui.tableSuppliers.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn nhà cung cấp!")
            return
        supplier_id = self.ui.tableSuppliers.item(row, 0).data(1000)
        reply = QMessageBox.question(
            self, "Xác nhận", "Bạn có chắc muốn xóa nhà cung cấp này?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            ok, msg = self.supplier_ctrl.delete_supplier(supplier_id)
            QMessageBox.information(self, "Thông báo", msg)
            if ok:
                self.load_suppliers()
                self.clear_supplier_form()

    def clear_supplier_form(self):
        self.ui.tableSuppliers.clearSelection()
        self.ui.txtSupplierName.clear()
        self.ui.txtSupplierPhone.clear()
        self.ui.txtSupplierEmail.clear()
        self.ui.txtSupplierAddress.clear()
        self.ui.txtSupplierProducts.clear()
        self.ui.txtSearchSupplier.clear()

    # ── NHẬP KHO ──────────────────────────────────────────────────────────────

    def import_stock(self):
        row = self.ui.tableSuppliers.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn nhà cung cấp trước khi nhập hàng!")
            return
        supplier_id   = self.ui.tableSuppliers.item(row, 0).data(1000)
        supplier_name = self.ui.tableSuppliers.item(row, 0).text()
        book_id = self.ui.comboImportBook.currentData()
        if book_id is None:
            QMessageBox.warning(self, "Lỗi", "Không có sách để nhập!")
            return
        quantity     = self.ui.spinImportQty.value()
        import_price = self.ui.spinImportPrice.value()
        reply = QMessageBox.question(
            self, "Xác nhận nhập kho",
            f"Nhập {quantity} cuốn từ [{supplier_name}]?\nGiá nhập: {import_price:,.0f} đ/cuốn",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply != QMessageBox.StandardButton.Yes:
            return
        ok, msg = self.db.import_books(supplier_id, book_id, quantity, import_price)
        QMessageBox.information(self, "Thông báo", msg)
        if ok:
            self.load_books()
            self._load_books_combo()
            self.ui.spinImportQty.setValue(1)
            self.ui.spinImportPrice.setValue(0)

    # ── LỊCH SỬ NHẬP ──────────────────────────────────────────────────────────

    def view_import_history(self):
        row = self.ui.tableSuppliers.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn nhà cung cấp!")
            return
        supplier_id   = self.ui.tableSuppliers.item(row, 0).data(1000)
        supplier_name = self.ui.tableSuppliers.item(row, 0).text()
        history       = self.supplier_ctrl.get_import_history(supplier_id)

        dlg = QDialog(self)
        dlg.setWindowTitle(f"Lịch sử nhập hàng — {supplier_name}")
        dlg.resize(720, 420)
        layout = QVBoxLayout(dlg)
        layout.addWidget(QLabel(f"Nhà cung cấp: <b>{supplier_name}</b>"))

        tbl = QTableWidget(dlg)
        tbl.setColumnCount(4)
        tbl.setHorizontalHeaderLabels(["Tên sách", "Số lượng", "Giá nhập", "Ngày nhập"])
        tbl.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        tbl.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        tbl.setRowCount(len(history))
        for r, h in enumerate(history):
            tbl.setItem(r, 0, QTableWidgetItem(h["book_title"]))
            tbl.setItem(r, 1, QTableWidgetItem(str(h["quantity"])))
            tbl.setItem(r, 2, QTableWidgetItem(f"{h['import_price']:,.0f}"))
            tbl.setItem(r, 3, QTableWidgetItem(str(h["imported_at"])))
        layout.addWidget(tbl)
        if not history:
            layout.addWidget(QLabel("Chưa có lịch sử nhập hàng."))
        dlg.exec()

    # =====================================================
    # BOOKS
    # =====================================================

    def load_books(self, keyword=""):

        books = self.controller.load_books(keyword)

        self.ui.tableBooks.setRowCount(0)

        for row, book in enumerate(books):

            self.ui.tableBooks.insertRow(row)

            item = QTableWidgetItem(book["title"])

            item.setData(1000, book["id"])

            item.setToolTip(
                f"{book['title']}\n"
                f"{book['author']}\n"
                f"{book['publisher']}"
            )

            self.ui.tableBooks.setItem(row, 0, item)

            self.ui.tableBooks.setItem(
                row, 1,
                QTableWidgetItem(book["category"])
            )

            self.ui.tableBooks.setItem(
                row, 2,
                QTableWidgetItem(book["author"])
            )

            self.ui.tableBooks.setItem(
                row, 3,
                QTableWidgetItem(book["publisher"])
            )

            self.ui.tableBooks.setItem(
                row, 4,
                QTableWidgetItem(str(book["price"]))
            )

            self.ui.tableBooks.setItem(
                row, 5,
                QTableWidgetItem(str(book["rental_price"]))
            )

            self.ui.tableBooks.setItem(
                row, 6,
                QTableWidgetItem(str(book["quantity"]))
            )

        if self.ui.tableBooks.rowCount() > 0:
            self.ui.tableBooks.selectRow(0)
            self.load_selected_book()

    
    def load_selected_book(self):

        row = self.ui.tableBooks.currentRow()

        if row < 0:
            return

        self.ui.txtBookName.setText(
            self.ui.tableBooks.item(row, 0).text()
        )

        # Set category combobox
        category_text = self.ui.tableBooks.item(row, 1).text()
        index = self.ui.txtCategory.findText(category_text)
        if index >= 0:
            self.ui.txtCategory.setCurrentIndex(index)

        self.ui.txtAuthor.setText(
            self.ui.tableBooks.item(row, 2).text()
        )

        self.ui.txtPublisher.setText(
            self.ui.tableBooks.item(row, 3).text()
        )

        self.ui.spinPriceSale.setValue(
            int(float(self.ui.tableBooks.item(row, 4).text()))
        )

        self.ui.spinPriceRent.setValue(
            int(float(self.ui.tableBooks.item(row, 5).text()))
        )

        self.ui.spinStock.setValue(
            int(self.ui.tableBooks.item(row, 6).text())
        )

    def add_book(self):
        title        = self.ui.txtBookName.text().strip()
        category     = self.ui.txtCategory.currentText().strip()
        author       = self.ui.txtAuthor.text().strip()
        publisher    = self.ui.txtPublisher.text().strip()
        price        = self.ui.spinPriceSale.value()
        rental_price = self.ui.spinPriceRent.value()
        quantity     = self.ui.spinStock.value()
        ok, message = self.controller.add_book(
            title, category, author, publisher, price, rental_price, quantity
        )
        QMessageBox.information(self, "Thông báo", message)
        if ok:
            self.load_books()
            self._load_books_combo()
            self.clear_book_form()

    def update_book(self):
        row = self.ui.tableBooks.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn sách")
            return
        book_id      = self.ui.tableBooks.item(row, 0).data(1000)
        title        = self.ui.txtBookName.text().strip()
        category     = self.ui.txtCategory.currentText().strip()
        author       = self.ui.txtAuthor.text().strip()
        publisher    = self.ui.txtPublisher.text().strip()
        price        = self.ui.spinPriceSale.value()
        rental_price = self.ui.spinPriceRent.value()
        quantity     = self.ui.spinStock.value()
        ok, message = self.controller.update_book(
            book_id, title, category, author, publisher, price, rental_price, quantity
        )
        QMessageBox.information(self, "Thông báo", message)
        if ok:
            self.load_books()
            self._load_books_combo()
            self.clear_book_form()
            self.ui.tableBooks.clearSelection()

    def delete_book(self):
        row = self.ui.tableBooks.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn sách")
            return
        book_id = self.ui.tableBooks.item(row, 0).data(1000)
        if self.db.is_book_rented(book_id):
            QMessageBox.warning(self, "Không thể xóa", "Sách đang được thuê, không thể xóa!")
            return
        reply = QMessageBox.question(
            self, "Xác nhận", "Bạn có chắc muốn xóa?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            ok, message = self.controller.delete_book(book_id)
            QMessageBox.information(self, "Thông báo", message)
            if ok:
                self.load_books()
                self._load_books_combo()
                self.clear_book_form()

    def search_book(self):
        self.load_books(self.ui.txtSearchBook.text().strip().lower())

    def clear_book_form(self):
        self.ui.txtBookName.clear()
        self.ui.txtSearchBook.clear()
        self.ui.txtSearchCustomer.clear()
        self.ui.txtSearchSupplier.clear()
        self.ui.tableBooks.clearSelection()
        self.ui.tableCustomers.clearSelection()
        self.ui.tableSuppliers.clearSelection()
        self.ui.txtCategory.setCurrentIndex(0)
        self.ui.txtAuthor.clear()
        self.ui.txtPublisher.clear()
        self.ui.spinPriceSale.setValue(0)
        self.ui.spinPriceRent.setValue(0)
        self.ui.spinStock.setValue(0)
        self.ui.tableBooks.clearSelection()
        self.ui.tableCustomers.clearSelection()
        self.ui.tableSuppliers.clearSelection()
        self.ui.txtSupplierName.clear()
        self.ui.txtCategory.setCurrentIndex(0)
        self.ui.txtAuthor.clear()
        self.ui.txtPublisher.clear()
        self.ui.txtSearchBook.clear()
        self.ui.spinPriceSale.setValue(0)
        self.ui.spinPriceRent.setValue(0)
        self.ui.spinStock.setValue(0)

    # =====================================================
    # CATEGORY MANAGEMENT
    # =====================================================

    def load_categories(self):
        """Load categories into comboboxes"""
        try:
            categories = self.controller.get_all_categories()
            self.ui.txtCategory.clear()
            if hasattr(self.ui, "cmbNewBookCategory"):
                self.ui.cmbNewBookCategory.clear()
            for cat in categories:
                self.ui.txtCategory.addItem(cat["name"])
                if hasattr(self.ui, "cmbNewBookCategory"):
                    self.ui.cmbNewBookCategory.addItem(cat["name"])

            # Load title and author options from all books
            books = self.controller.load_books()
            title_set = []
            author_set = []
            for book in books:
                if book["title"] not in title_set:
                    title_set.append(book["title"])
                if book["author"] not in author_set:
                    author_set.append(book["author"])

            if hasattr(self.ui, "cmbNewBookTitle"):
                self.ui.cmbNewBookTitle.clear()
                self.ui.cmbNewBookTitle.addItems(title_set)
            if hasattr(self.ui, "cmbNewBookAuthor"):
                self.ui.cmbNewBookAuthor.clear()
                self.ui.cmbNewBookAuthor.addItems(author_set)
        except Exception as e:
            QMessageBox.warning(self, "Lỗi", f"Lỗi tải danh mục: {str(e)}")

    def init_category_management(self):
        """Connect category tab actions and load the category list."""
        if not hasattr(self.ui, "btnAddNewCategory"):
            return
        self.ui.btnAddNewCategory.clicked.connect(self.add_book_from_category_tab)
        if hasattr(self.ui, "btnEditNewCategory"):
            self.ui.btnEditNewCategory.clicked.connect(self.edit_book_from_category_tab)
        if hasattr(self.ui, "btnAddBulkCategories"):
            self.ui.btnAddBulkCategories.clicked.connect(self.add_bulk_categories)
        self.ui.btnEditCategory.clicked.connect(self.edit_selected_category)
        self.ui.btnDeleteCategory.clicked.connect(self.delete_selected_category)
        self.ui.btnRefreshCategory.clicked.connect(self.refresh_category_list)
        self.ui.tableCategoryList.itemSelectionChanged.connect(self.on_category_row_selected)
        self.ui.tableCategoryList.cellClicked.connect(self.on_category_row_selected)
        self.ui.tableCategoryList.currentCellChanged.connect(self.on_category_row_selected)
        self.refresh_category_list()

    def refresh_category_list(self):
        self.load_categories()
        self.load_category_table()
        if self.ui.tableCategoryList.rowCount() > 0:
            self.ui.tableCategoryList.selectRow(0)
            self.on_category_row_selected(0, 0)
        else:
            self.clear_category_form()
        if hasattr(self.ui, "txtBulkCategories"):
            self.ui.txtBulkCategories.clear()

    def clear_category_form(self):
        if hasattr(self.ui, "cmbNewBookTitle") and self.ui.cmbNewBookTitle.count() > 0:
            self.ui.cmbNewBookTitle.setCurrentIndex(0)
        if hasattr(self.ui, "cmbNewBookCategory") and self.ui.cmbNewBookCategory.count() > 0:
            self.ui.cmbNewBookCategory.setCurrentIndex(0)
        if hasattr(self.ui, "cmbNewBookAuthor") and self.ui.cmbNewBookAuthor.count() > 0:
            self.ui.cmbNewBookAuthor.setCurrentIndex(0)
        if hasattr(self.ui, "txtNewBookPublisher"):
            self.ui.txtNewBookPublisher.clear()
        if hasattr(self.ui, "spinNewBookPrice"):
            self.ui.spinNewBookPrice.setValue(0)
        if hasattr(self.ui, "spinNewBookRental"):
            self.ui.spinNewBookRental.setValue(0)
        if hasattr(self.ui, "spinNewBookStock"):
            self.ui.spinNewBookStock.setValue(0)

    def load_category_table(self):
        try:
            categories = self.controller.get_all_categories()
            self.ui.tableCategoryList.setRowCount(0)
            row = 0
            for cat in categories:
                books = self.controller.get_books_by_category(cat["name"])
                if books:
                    for book in books:
                        self.ui.tableCategoryList.insertRow(row)
                        title_item = QTableWidgetItem(book["title"])
                        title_item.setData(Qt.ItemDataRole.UserRole, book["id"])
                        category_item = QTableWidgetItem(cat["name"])
                        category_item.setData(Qt.ItemDataRole.UserRole, cat["id"])
                        author_item = QTableWidgetItem(book["author"])
                        publisher_item = QTableWidgetItem(book["publisher"])
                        price_item = QTableWidgetItem(f"{book['price']:,}")
                        rental_item = QTableWidgetItem(f"{book['rental_price']:,}")
                        quantity_item = QTableWidgetItem(str(book["quantity"]))

                        title_item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
                        category_item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
                        author_item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
                        publisher_item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
                        price_item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignRight)
                        rental_item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignRight)
                        quantity_item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignCenter)

                        self.ui.tableCategoryList.setItem(row, 0, title_item)
                        self.ui.tableCategoryList.setItem(row, 1, category_item)
                        self.ui.tableCategoryList.setItem(row, 2, author_item)
                        self.ui.tableCategoryList.setItem(row, 3, publisher_item)
                        self.ui.tableCategoryList.setItem(row, 4, price_item)
                        self.ui.tableCategoryList.setItem(row, 5, rental_item)
                        self.ui.tableCategoryList.setItem(row, 6, quantity_item)
                        row += 1
                else:
                    self.ui.tableCategoryList.insertRow(row)
                    title_item = QTableWidgetItem("Chưa có sách")
                    category_item = QTableWidgetItem(cat["name"])
                    category_id = cat["id"] if "id" in cat.keys() else None
                    category_item.setData(Qt.ItemDataRole.UserRole, category_id)
                    title_item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
                    category_item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
                    self.ui.tableCategoryList.setItem(row, 0, title_item)
                    self.ui.tableCategoryList.setItem(row, 1, category_item)
                    for col in range(2, 7):
                        item = QTableWidgetItem("-")
                        item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignCenter)
                        self.ui.tableCategoryList.setItem(row, col, item)
                    row += 1

            self.ui.tableCategoryList.resizeRowsToContents()
        except Exception as e:
            QMessageBox.warning(self, "Lỗi", f"Không thể tải danh mục: {str(e)}")

    def on_category_row_selected(self, row=None, column=None):
        if row is None:
            row = self.ui.tableCategoryList.currentRow()
        if row < 0:
            return

        name_item = self.ui.tableCategoryList.item(row, 1)
        if name_item is None:
            return

        category_name = name_item.text()
        if hasattr(self.ui, "cmbNewBookCategory"):
            index = self.ui.cmbNewBookCategory.findText(category_name)
            if index >= 0:
                self.ui.cmbNewBookCategory.setCurrentIndex(index)

        # Nếu bảng danh mục chứa thông tin sách, hiển thị chi tiết lên form thêm/sửa sách
        if hasattr(self.ui, "cmbNewBookTitle"):
            title_item = self.ui.tableCategoryList.item(row, 0)
            author_item = self.ui.tableCategoryList.item(row, 2)
            publisher_item = self.ui.tableCategoryList.item(row, 3)
            price_item = self.ui.tableCategoryList.item(row, 4)
            rental_item = self.ui.tableCategoryList.item(row, 5)
            quantity_item = self.ui.tableCategoryList.item(row, 6)

            if title_item is not None and title_item.text() != "Chưa có sách":
                self.ui.cmbNewBookTitle.setCurrentText(title_item.text())
                self.ui.cmbNewBookAuthor.setCurrentText(author_item.text() if author_item else "")
                self.ui.txtNewBookPublisher.setText(publisher_item.text() if publisher_item else "")

                try:
                    self.ui.spinNewBookPrice.setValue(int(float(price_item.text())))
                except Exception:
                    self.ui.spinNewBookPrice.setValue(0)
                try:
                    self.ui.spinNewBookRental.setValue(int(float(rental_item.text())))
                except Exception:
                    self.ui.spinNewBookRental.setValue(0)
                try:
                    self.ui.spinNewBookStock.setValue(int(quantity_item.text()))
                except Exception:
                    self.ui.spinNewBookStock.setValue(0)
            else:
                if hasattr(self.ui, "cmbNewBookTitle") and self.ui.cmbNewBookTitle.count() > 0:
                    self.ui.cmbNewBookTitle.setCurrentIndex(0)
                if hasattr(self.ui, "cmbNewBookAuthor") and self.ui.cmbNewBookAuthor.count() > 0:
                    self.ui.cmbNewBookAuthor.setCurrentIndex(0)
                self.ui.txtNewBookPublisher.clear()
                self.ui.spinNewBookPrice.setValue(0)
                self.ui.spinNewBookRental.setValue(0)
                self.ui.spinNewBookStock.setValue(0)

    def add_book_from_category_tab(self):
        if not hasattr(self.ui, "cmbNewBookTitle"):
            return

        title = self.ui.cmbNewBookTitle.currentText().strip()
        category = self.ui.cmbNewBookCategory.currentText().strip() if hasattr(self.ui, "cmbNewBookCategory") else ""
        author = self.ui.cmbNewBookAuthor.currentText().strip()
        publisher = self.ui.txtNewBookPublisher.text().strip()
        price = self.ui.spinNewBookPrice.value()
        rental_price = self.ui.spinNewBookRental.value()
        quantity = self.ui.spinNewBookStock.value()

        if not title or not category:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ tên sách và thể loại")
            return

        success, message = self.controller.add_book(
            title, category, author, publisher,
            price, rental_price, quantity
        )
        if success:
            QMessageBox.information(self, "Thành công", message)
            self.refresh_category_list()
        else:
            QMessageBox.warning(self, "Lỗi", message)

    def add_bulk_categories(self):
        if not hasattr(self.ui, "txtBulkCategories"):
            return

        raw_text = self.ui.txtBulkCategories.toPlainText().strip()
        if not raw_text:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập ít nhất một thể loại")
            return

        category_names = [line.strip() for line in raw_text.splitlines() if line.strip()]
        if not category_names:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập ít nhất một thể loại")
            return

        added = []
        failed = []
        for name in category_names:
            success, message = self.controller.add_category(name)
            if success:
                added.append(name)
            else:
                failed.append(f"{name}: {message}")

        if added:
            self.refresh_category_list()
            self.ui.txtBulkCategories.clear()

        info_message = []
        if added:
            info_message.append(f"Đã thêm {len(added)} thể loại.")
        if failed:
            info_message.append("Không thêm được:\n" + "\n".join(failed))

        QMessageBox.information(self, "Kết quả", "\n".join(info_message))

    def edit_book_from_category_tab(self):
        row = self.ui.tableCategoryList.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn sách để sửa")
            return

        title_item = self.ui.tableCategoryList.item(row, 0)
        if title_item is None or title_item.text() == "Chưa có sách":
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn một sách hợp lệ để sửa")
            return

        book_id = title_item.data(Qt.ItemDataRole.UserRole)
        if book_id is None:
            QMessageBox.warning(self, "Lỗi", "Không tìm thấy ID sách để sửa")
            return

        title = self.ui.cmbNewBookTitle.currentText().strip()
        category = self.ui.cmbNewBookCategory.currentText().strip() if hasattr(self.ui, "cmbNewBookCategory") else ""
        author = self.ui.cmbNewBookAuthor.currentText().strip()
        publisher = self.ui.txtNewBookPublisher.text().strip()
        price = self.ui.spinNewBookPrice.value()
        rental_price = self.ui.spinNewBookRental.value()
        quantity = self.ui.spinNewBookStock.value()

        if not title or not category:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ tên sách và thể loại")
            return

        success, message = self.controller.update_book(
            book_id, title, category, author,
            publisher, price, rental_price, quantity
        )
        if success:
            QMessageBox.information(self, "Thành công", message)
            self.refresh_category_list()
        else:
            QMessageBox.warning(self, "Lỗi", message)


    def edit_selected_category(self):
        row = self.ui.tableCategoryList.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn danh mục để cập nhật")
            return
        category_id = self.ui.tableCategoryList.item(row, 1).data(Qt.ItemDataRole.UserRole)
        current_name = self.ui.tableCategoryList.item(row, 1).text()
        from PyQt6.QtWidgets import QInputDialog
        text, ok = QInputDialog.getText(
            self,
            "Cập nhật danh mục",
            "Tên danh mục mới:",
            text=current_name
        )
        if ok and text.strip():
            new_name = text.strip()
            success, message = self.controller.update_category(category_id, new_name)
            if success:
                QMessageBox.information(self, "Thành công", message)
                self.refresh_category_list()
            else:
                QMessageBox.warning(self, "Lỗi", message)

    def delete_selected_category(self):
        row = self.ui.tableCategoryList.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn danh mục để xóa")
            return
        category_id = self.ui.tableCategoryList.item(row, 1).data(Qt.ItemDataRole.UserRole)
        category_name = self.ui.tableCategoryList.item(row, 1).text()
        reply = QMessageBox.question(
            self,
            "Xác nhận xóa",
            f"Bạn có chắc muốn xóa danh mục '{category_name}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            success, message = self.controller.delete_category(category_id)
            QMessageBox.information(self, "Thông báo", message)
            self.refresh_category_list()

    def add_category_dialog(self):
        """Show dialog to add a new category"""
        from PyQt6.QtWidgets import QInputDialog
        text, ok = QInputDialog.getText(
            self, 
            "Thêm danh mục mới", 
            "Nhập tên danh mục:"
        )
        if ok and text.strip():
            category_name = text.strip()
            success, message = self.controller.add_category(category_name)
            if success:
                QMessageBox.information(self, "Thành công", message)
                self.load_categories()
            else:
                QMessageBox.warning(self, "Lỗi", message)

    def manage_categories(self):
        """Open category management dialog"""
        from PyQt6.QtWidgets import QInputDialog
        dlg = QDialog(self)
        dlg.setWindowTitle("Quản lý danh mục thể loại")
        dlg.resize(500, 400)
        
        layout = QVBoxLayout(dlg)
        
        # Add new category section
        add_layout = QHBoxLayout()
        txt_category = QLineEdit()
        txt_category.setPlaceholderText("Nhập tên danh mục mới...")
        btn_add = QPushButton("Thêm danh mục")
        add_layout.addWidget(txt_category)
        add_layout.addWidget(btn_add)
        layout.addLayout(add_layout)
        
        # Categories table
        tbl = QTableWidget()
        tbl.setColumnCount(2)
        tbl.setHorizontalHeaderLabels(["ID", "Tên danh mục"])
        tbl.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        tbl.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        tbl.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        layout.addWidget(tbl)
        
        # Delete button
        btn_delete = QPushButton("Xóa danh mục")
        btn_delete.setStyleSheet("background-color: #e74c3c; color: white;")
        layout.addWidget(btn_delete)
        
        # Load categories into table
        def load_table():
            categories = self.controller.get_all_categories()
            tbl.setRowCount(0)
            for idx, cat in enumerate(categories):
                tbl.insertRow(idx)
                tbl.setItem(idx, 0, QTableWidgetItem(str(cat["id"])))
                item = QTableWidgetItem(cat["name"])
                item.setData(Qt.ItemDataRole.UserRole, cat["id"])
                tbl.setItem(idx, 1, item)
        
        # Add category handler
        def add_category():
            name = txt_category.text().strip()
            if not name:
                QMessageBox.warning(dlg, "Lỗi", "Vui lòng nhập tên danh mục")
                return
            success, message = self.controller.add_category(name)
            if success:
                txt_category.clear()
                load_table()
                self.load_categories()
                QMessageBox.information(dlg, "Thành công", message)
            else:
                QMessageBox.warning(dlg, "Lỗi", message)
        
        # Delete category handler
        def delete_category():
            row = tbl.currentRow()
            if row < 0:
                QMessageBox.warning(dlg, "Lỗi", "Vui lòng chọn danh mục để xóa")
                return
            category_id = tbl.item(row, 1).data(Qt.ItemDataRole.UserRole)
            category_name = tbl.item(row, 1).text()
            reply = QMessageBox.question(
                dlg,
                "Xác nhận xóa",
                f"Bạn có chắc muốn xóa danh mục '{category_name}'?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.Yes:
                success, message = self.controller.delete_category(category_id)
                QMessageBox.information(dlg, "Thông báo", message)
                load_table()
                self.load_categories()
        
        btn_add.clicked.connect(add_category)
        btn_delete.clicked.connect(delete_category)
        
        load_table()
        dlg.exec()

    def reload_all(self):

        self.ui.txtSearchBook.clear()
        self.ui.txtSearchCustomer.clear()
        self.ui.txtSearchSupplier.clear()

        self.ui.tableBooks.clearSelection()
        self.ui.tableCustomers.clearSelection()
        self.ui.tableSuppliers.clearSelection()
        

        self.load_categories()
        self.load_books()
        self.load_customers()
        self.load_suppliers()

        self.clear_book_form()
        self.clear_supplier_form()

    # =====================================================
    # CUSTOMERS
    # =====================================================

    def reload_customers(self):
        self.load_customers()

    def open_history(self):
        row = self.ui.tableCustomers.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn khách hàng!")
            return
        user_id = self.ui.tableCustomers.item(row, 0).data(1000)
        self.history = HistoryWindow({"id": user_id})
        self.history.show()

    # ── FIX: dùng đúng tên cột DB (fullname, phone, email, role, is_locked) ──
    def load_customers(self, keyword=""):
        customers = self.db.get_customers(keyword)
        self.ui.tableCustomers.setRowCount(0)
        for row, c in enumerate(customers):
            self.ui.tableCustomers.insertRow(row)
            code_item = QTableWidgetItem(c["username"] or "")
            code_item.setData(1000, c["id"])
            self.ui.tableCustomers.setItem(row, 0, code_item)
            self.ui.tableCustomers.setItem(row, 1, QTableWidgetItem(c["phone"] or ""))
            self.ui.tableCustomers.setItem(row, 2, QTableWidgetItem(c["address"] or ""))
            self.ui.tableCustomers.setItem(row, 3, QTableWidgetItem(c["birthday"] or ""))
            self.ui.tableCustomers.setItem(row, 4, QTableWidgetItem(c["gender"] or ""))
            self.ui.tableCustomers.setItem(row, 5, QTableWidgetItem(c["email"] or ""))
            status = "🔒 Khóa" if c["is_locked"] == 1 else "✅ Hoạt động"
            self.ui.tableCustomers.setItem(row, 6, QTableWidgetItem(status))

    def load_staff(self, keyword=""):
        staff = self.db.get_staff(keyword)
        self.ui.tableStaff.setRowCount(0)
        for row, s in enumerate(staff):
            self.ui.tableStaff.insertRow(row)
            item = QTableWidgetItem(s["fullname"] or "")
            item.setData(1000, s["id"])
            self.ui.tableStaff.setItem(row, 0, item)
            self.ui.tableStaff.setItem(row, 1, QTableWidgetItem(s["username"] or ""))
            self.ui.tableStaff.setItem(row, 2, QTableWidgetItem(s["email"] or ""))
            self.ui.tableStaff.setItem(row, 3, QTableWidgetItem(s["phone"] or ""))
            self.ui.tableStaff.setItem(row, 4, QTableWidgetItem(s["role"] or ""))
            self.ui.tableStaff.setItem(row, 5, QTableWidgetItem(self.format_vnd(s["salary"])))
            password_plain = s["password_plain"] if "password_plain" in s.keys() else ""
            self.ui.tableStaff.setItem(row, 6, QTableWidgetItem(password_plain or ""))
            status = "Hoạt động" if s["is_locked"] == 0 else "Tạm khóa"
            item_status = QTableWidgetItem(status)
            if status == "Hoạt động":
                item_status.setForeground(QColor("#27ae60"))
            else:
                item_status.setForeground(QColor("#f39c12"))
            self.ui.tableStaff.setItem(row, 7, item_status)

    # ── FIX: load_selected_customer theo style customer_controller ──
    def load_selected_customer(self):
        row = self.ui.tableCustomers.currentRow()
        if row < 0:
            return
        # tableCustomers không có form input riêng nên chỉ giữ selection
        # các nút delete/update/history dùng currentRow() sẽ hoạt động đúng

    def load_selected_staff(self):
        row = self.ui.tableStaff.currentRow()
        if row < 0:
            return

        user_id = self.ui.tableStaff.item(row, 0).data(1000)
        name = self.ui.tableStaff.item(row, 0).text()
        username = self.ui.tableStaff.item(row, 1).text()
        email = self.ui.tableStaff.item(row, 2).text()
        phone = self.ui.tableStaff.item(row, 3).text()
        role = self.ui.tableStaff.item(row, 4).text()
        salary = self.ui.tableStaff.item(row, 5).text()
        status = self.ui.tableStaff.item(row, 7).text()

        staff = self.db.get_user_by_id(user_id) if user_id is not None else None
        avatar_path = staff["avatar_path"] if staff and "avatar_path" in staff.keys() else None
        if avatar_path:
            pixmap = QPixmap(avatar_path)
            if not pixmap.isNull():
                self.ui.lblAvatar.setPixmap(
                    pixmap.scaled(
                        self.ui.lblAvatar.size(),
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation
                    )
                )
                self.ui.lblAvatar.setText("")
            else:
                self.ui.lblAvatar.setPixmap(QPixmap())
                self.ui.lblAvatar.setText("👨")
        else:
            self.ui.lblAvatar.setPixmap(QPixmap())
            self.ui.lblAvatar.setText("👨")

        self.ui.lblStaffName.setText(name)
        self.ui.lblStaffRole.setText(role)
        self.ui.lblInfo.setText(
            f"Email: {email}\n\nSĐT: {phone}\n\nLương: {salary}\n\nTrạng thái: {status}"
        )

    def change_avatar(self):
        row = self.ui.tableStaff.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn nhân viên trước khi đổi ảnh.")
            return
        user_id = self.ui.tableStaff.item(row, 0).data(1000)
        path, _ = QFileDialog.getOpenFileName(self, "Chọn ảnh đại diện", "", "Ảnh (*.png *.jpg *.jpeg *.bmp)")
        if not path:
            return
        pixmap = QPixmap(path)
        if pixmap.isNull():
            QMessageBox.warning(self, "Lỗi", "Không thể mở ảnh đã chọn.")
            return
        self.ui.lblAvatar.setPixmap(
            pixmap.scaled(self.ui.lblAvatar.size(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        )
        self.ui.lblAvatar.setText("")

        if user_id is not None:
            self.db.update_staff(
                user_id,
                self.ui.tableStaff.item(row, 0).text(),
                self.ui.tableStaff.item(row, 3).text(),
                self.ui.tableStaff.item(row, 2).text(),
                0 if "Hoạt động" in self.ui.tableStaff.item(row, 7).text() else 1,
                salary=self.parse_vnd(self.ui.tableStaff.item(row, 5).text()),
                avatar_path=path
            )

    def search_customer(self):
        self.load_customers(self.ui.txtSearchCustomer.text().strip().lower())

    def delete_customer(self):
        row = self.ui.tableCustomers.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn khách hàng!")
            return
        customer_id = self.ui.tableCustomers.item(row, 0).data(1000)
        name = self.ui.tableCustomers.item(row, 0).text()
        reply = QMessageBox.question(
            self, "Xác nhận", f"Xóa khách hàng '{name}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            ok, msg = self.db.delete_customer(customer_id)
            QMessageBox.information(self, "Thông báo", msg)
            if ok:
                self.load_customers()

    def update_customer(self):
        """Toggle khóa/mở khóa tài khoản khách hàng."""
        row = self.ui.tableCustomers.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn khách hàng!")
            return
        customer_id    = self.ui.tableCustomers.item(row, 0).data(1000)
        fullname       = self.ui.tableCustomers.item(row, 0).text()
        phone          = self.ui.tableCustomers.item(row, 1).text()
        email          = self.ui.tableCustomers.item(row, 5).text()
        current_status = self.ui.tableCustomers.item(row, 6).text()
        is_locked = 0 if "Khóa" in current_status else 1
        ok, msg = self.db.update_customer(customer_id, fullname, phone, email, is_locked)
        QMessageBox.information(self, "Thông báo", msg)
        if ok:
            self.load_customers()

    def search_staff(self):
        keyword = self.ui.txtSearchStaff.text().strip().lower()
        role = self.ui.comboRole.currentText()
        status = self.ui.comboStatus.currentText()
        for row in range(self.ui.tableStaff.rowCount()):
            name = self.ui.tableStaff.item(row, 0).text().lower()
            role_value = self.ui.tableStaff.item(row, 4).text()
            status_value = self.ui.tableStaff.item(row, 7).text()
            visible = True
            if keyword and keyword not in name:
                visible = False
            if role != "Tất cả chức vụ" and role_value != role:
                visible = False
            if status != "Tất cả trạng thái" and status_value != status:
                visible = False
            self.ui.tableStaff.setRowHidden(row, not visible)

    def refresh_staff(self):
        self.ui.txtSearchStaff.clear()
        self.ui.comboRole.setCurrentIndex(0)
        self.ui.comboStatus.setCurrentIndex(0)
        for row in range(self.ui.tableStaff.rowCount()):
            self.ui.tableStaff.setRowHidden(row, False)

    def add_staff(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Thêm nhân viên")
        dialog.setMinimumWidth(380)

        form = QFormLayout()
        txt_name = QLineEdit()
        txt_email = QLineEdit()
        txt_phone = QLineEdit()
        txt_username = QLineEdit()
        txt_password = QLineEdit()
        txt_password.setEchoMode(QLineEdit.EchoMode.Password)
        txt_salary = QLineEdit()
        combo_status = QComboBox()
        combo_status.addItems(["Hoạt động", "Tạm khóa", "Nghỉ việc"])

        form.addRow("Họ tên:", txt_name)
        form.addRow("Email:", txt_email)
        form.addRow("SĐT:", txt_phone)
        form.addRow("Tên đăng nhập:", txt_username)
        form.addRow("Mật khẩu:", txt_password)
        form.addRow("Lương:", txt_salary)
        form.addRow("Trạng thái:", combo_status)

        btn_box = QHBoxLayout()
        btn_save = QPushButton("Lưu")
        btn_cancel = QPushButton("Hủy")
        btn_box.addStretch(1)
        btn_box.addWidget(btn_save)
        btn_box.addWidget(btn_cancel)

        layout = QVBoxLayout(dialog)
        layout.addLayout(form)
        layout.addLayout(btn_box)

        btn_save.clicked.connect(dialog.accept)
        btn_cancel.clicked.connect(dialog.reject)

        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        name = txt_name.text().strip()
        email = txt_email.text().strip()
        phone = txt_phone.text().strip()
        username = txt_username.text().strip()
        password = txt_password.text().strip()
        salary = txt_salary.text().strip()
        status = combo_status.currentText()
        role = "Nhân viên"

        if not name or not email or not phone or not username or not password or not salary:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ thông tin nhân viên.")
            return

        try:
            salary_value = self.parse_vnd(salary)
        except ValueError:
            QMessageBox.warning(self, "Lỗi", "Lương phải là số.")
            return

        is_locked = 0 if status == "Hoạt động" else 1
        ok, msg = self.db.add_staff(name, username, password, phone, email, salary_value, role, is_locked)
        if not ok:
            QMessageBox.warning(self, "Lỗi", msg)
            return

        QMessageBox.information(
            self,
            "Thông báo",
            f"{msg}\nUsername: {username}\nMật khẩu: {password}"
        )
        self.load_staff()
        self.ui.tableStaff.selectRow(self.ui.tableStaff.rowCount() - 1)
        self.load_selected_staff()

    def edit_staff(self):
        row = self.ui.tableStaff.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn nhân viên!")
            return

        user_id = self.ui.tableStaff.item(row, 0).data(1000)
        if user_id is None:
            QMessageBox.warning(self, "Lỗi", "Không tìm thấy thông tin nhân viên.")
            return

        current_name = self.ui.tableStaff.item(row, 0).text()
        current_username = self.ui.tableStaff.item(row, 1).text()
        current_email = self.ui.tableStaff.item(row, 2).text()
        current_phone = self.ui.tableStaff.item(row, 3).text()
        current_salary = self.ui.tableStaff.item(row, 5).text()
        current_status = self.ui.tableStaff.item(row, 7).text()

        dialog = QDialog(self)
        dialog.setWindowTitle("Sửa nhân viên")
        dialog.setMinimumWidth(380)

        form = QFormLayout()
        txt_name = QLineEdit(current_name)
        txt_email = QLineEdit(current_email)
        txt_phone = QLineEdit(current_phone)
        txt_salary_edit = QLineEdit(current_salary)
        txt_password = QLineEdit()
        txt_password.setEchoMode(QLineEdit.EchoMode.Password)
        txt_password.setPlaceholderText("Để trống nếu không đổi")
        combo_status = QComboBox()
        combo_status.addItems(["Hoạt động", "Tạm khóa", "Nghỉ việc"])
        combo_status.setCurrentText(current_status)

        form.addRow("Họ tên:", txt_name)
        form.addRow("Email:", txt_email)
        form.addRow("SĐT:", txt_phone)
        form.addRow("Lương:", txt_salary_edit)
        form.addRow("Mật khẩu:", txt_password)
        form.addRow("Trạng thái:", combo_status)

        btn_box = QHBoxLayout()
        btn_save = QPushButton("Lưu")
        btn_cancel = QPushButton("Hủy")
        btn_box.addStretch(1)
        btn_box.addWidget(btn_save)
        btn_box.addWidget(btn_cancel)

        layout = QVBoxLayout(dialog)
        layout.addLayout(form)
        layout.addLayout(btn_box)

        btn_save.clicked.connect(dialog.accept)
        btn_cancel.clicked.connect(dialog.reject)

        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        name = txt_name.text().strip()
        email = txt_email.text().strip()
        phone = txt_phone.text().strip()
        salary = txt_salary_edit.text().strip()
        password = txt_password.text().strip()
        status = combo_status.currentText()

        if not name or not email or not phone or not salary:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ thông tin nhân viên.")
            return

        try:
            salary_value = self.parse_vnd(salary)
        except ValueError:
            QMessageBox.warning(self, "Lỗi", "Lương phải là số.")
            return

        is_locked = 0 if status == "Hoạt động" else 1
        ok, msg = self.db.update_staff(user_id, name, phone, email, is_locked, salary_value, password if password else None)
        if not ok:
            QMessageBox.warning(self, "Lỗi", msg)
            return

        QMessageBox.information(self, "Thông báo", msg)
        self.load_staff()
        self.ui.tableStaff.selectRow(row)
        self.load_selected_staff()

    def lock_staff(self):
        row = self.ui.tableStaff.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn nhân viên!")
            return
        user_id = self.ui.tableStaff.item(row, 0).data(1000)
        if user_id is None:
            QMessageBox.warning(self, "Lỗi", "Không tìm thấy thông tin nhân viên.")
            return

        item_status = self.ui.tableStaff.item(row, 7)
        current = item_status.text()
        if current == "Hoạt động":
            new_status = "Tạm khóa"
            is_locked = 1
        elif current == "Tạm khóa":
            new_status = "Hoạt động"
            is_locked = 0
        else:
            QMessageBox.information(self, "Thông báo", "Không thể thay đổi trạng thái nhân viên đã nghỉ việc.")
            return

        ok, msg = self.db.update_user_lock(user_id, is_locked)
        if ok:
            item_status.setText(new_status)
            item_status.setForeground(QColor("#27ae60") if is_locked == 0 else QColor("#f39c12"))
            self.load_selected_staff()
        else:
            QMessageBox.warning(self, "Lỗi", msg)

    def delete_staff(self):
        row = self.ui.tableStaff.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn nhân viên!")
            return
        user_id = self.ui.tableStaff.item(row, 0).data(1000)
        if user_id is None:
            QMessageBox.warning(self, "Lỗi", "Không tìm thấy thông tin nhân viên.")
            return
        name = self.ui.tableStaff.item(row, 0).text()
        reply = QMessageBox.question(
            self, "Xác nhận", f"Xóa nhân viên '{name}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            ok, msg = self.db.delete_user(user_id)
            QMessageBox.information(self, "Thông báo", msg)
            if ok:
                self.load_staff()

    # =====================================================
    # LOGOUT
    # =====================================================

    def logout(self):
        self.login_window.show()
        self.close()