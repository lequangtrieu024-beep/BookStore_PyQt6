from PyQt6.QtWidgets import (
    QMainWindow,
    QMessageBox,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QLabel,
    QLineEdit,
    QComboBox,
    QPushButton,
    QFileDialog
)
from PyQt6.QtCore import Qt, QDate
import zipfile
from xml.sax.saxutils import escape

from ui.ui_staff import Ui_MainWindow
from views.history_window import HistoryWindow
from models.database import Database
from controllers.staff_controller import StaffController


class StaffWindow(QMainWindow):

    def __init__(self, user, login_window):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # ================= DATABASE =================
        self.db = Database()

        self.setWindowTitle("Trang Nhân Viên")

        self.user = user
        self.login_window = login_window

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

        self.controller = StaffController(self, user, login_window)

        self.setup_tables()
        self.setup_events()

        self.load_categories()
        self.load_books()
        self.load_customers()
        self.load_rentals()

    # ================= SETUP =================

    def setup_tables(self):
        if hasattr(self.ui, "tableCustomers_2"):
            self.ui.tableCustomers_2.horizontalHeader().setSectionResizeMode(
                QHeaderView.ResizeMode.Stretch
            )
        if hasattr(self.ui, "tableSaleInvoices"):
            self.ui.tableSaleInvoices.horizontalHeader().setSectionResizeMode(
                QHeaderView.ResizeMode.Stretch
            )
        if hasattr(self.ui, "tableStaff"):
            self.ui.tableStaff.horizontalHeader().setSectionResizeMode(
                QHeaderView.ResizeMode.Stretch
            )
        if hasattr(self.ui, "tableBooks_2"):
            self.ui.tableBooks_2.horizontalHeader().setSectionResizeMode(
                QHeaderView.ResizeMode.Stretch
            )

    def setup_events(self):
        if hasattr(self.ui, "btnLogout_2"):
            self.ui.btnLogout_2.clicked.connect(self.logout)

        if hasattr(self.ui, "btnAddBook"):
            self.ui.btnAddBook.clicked.connect(self.add_book)
        if hasattr(self.ui, "btnUpdateBook"):
            self.ui.btnUpdateBook.clicked.connect(self.update_book)
        if hasattr(self.ui, "btnDeleteBook"):
            self.ui.btnDeleteBook.clicked.connect(self.delete_book)
        if hasattr(self.ui, "btnRefreshBook"):
            self.ui.btnRefreshBook.clicked.connect(self.clear_book_form)
        if hasattr(self.ui, "btnNewBook"):
            self.ui.btnNewBook.clicked.connect(self.clear_book_form)
        if hasattr(self.ui, "btnRefreshTop"):
            self.ui.btnRefreshTop.clicked.connect(self.load_books)
        if hasattr(self.ui, "btnSearchBook"):
            self.ui.btnSearchBook.clicked.connect(self.search_book)
        if hasattr(self.ui, "btnFilterBook"):
            self.ui.btnFilterBook.clicked.connect(self.filter_books)
        if hasattr(self.ui, "tableBooks_2"):
            self.ui.tableBooks_2.itemSelectionChanged.connect(self.load_selected_book)

        if hasattr(self.ui, "btnViewHistory"):
            self.ui.btnViewHistory.clicked.connect(self.open_history)
        if hasattr(self.ui, "btnSearchInvoice"):
            self.ui.btnSearchInvoice.clicked.connect(self.load_sale_invoices)
        if hasattr(self.ui, "btnPrintInvoice"):
            self.ui.btnPrintInvoice.clicked.connect(self.print_selected_invoice)
        if hasattr(self.ui, "btnCreateInvoice"):
            self.ui.btnCreateInvoice.clicked.connect(self.create_invoice)
        if hasattr(self.ui, "btnResetSale"):
            self.ui.btnResetSale.clicked.connect(self.reset_sale_form)
        if hasattr(self.ui, "btnAddSaleCustomer"):
            self.ui.btnAddSaleCustomer.clicked.connect(self.not_implemented)

        if hasattr(self.ui, "btnCreateRental"):
            self.ui.btnCreateRental.clicked.connect(self.create_rental)
        if hasattr(self.ui, "btnClearRentForm"):
            self.ui.btnClearRentForm.clicked.connect(self.clear_rent_form)
        if hasattr(self.ui, "btnLoadRentals"):
            self.ui.btnLoadRentals.clicked.connect(self.load_rentals)
        if hasattr(self.ui, "btnSearchRentals"):
            self.ui.btnSearchRentals.clicked.connect(self.search_rentals)
        if hasattr(self.ui, "btnOpenReturnPage"):
            self.ui.btnOpenReturnPage.clicked.connect(self.show_return_page)
        if hasattr(self.ui, "btnReturnRental"):
            self.ui.btnReturnRental.clicked.connect(self.return_rental)
        if hasattr(self.ui, "comboRentCustomer"):
            self.ui.comboRentCustomer.currentIndexChanged.connect(self.update_rent_customer_info)
        if hasattr(self.ui, "comboRentBook"):
            self.ui.comboRentBook.currentIndexChanged.connect(self.update_rent_book_info)
        if hasattr(self.ui, "spinRentQuantity"):
            self.ui.spinRentQuantity.valueChanged.connect(self.update_rental_summary)
        if hasattr(self.ui, "spinRentDays"):
            self.ui.spinRentDays.valueChanged.connect(self.update_rental_summary)
        if hasattr(self.ui, "dateRentDate"):
            self.ui.dateRentDate.dateChanged.connect(self.update_rental_summary)
        if hasattr(self.ui, "tableRentalsStaff"):
            self.ui.tableRentalsStaff.cellDoubleClicked.connect(lambda *_: self.return_rental())
            self.ui.tableRentalsStaff.itemSelectionChanged.connect(self.load_selected_rental)
        if hasattr(self.ui, "btnAddSaleBook"):
            self.ui.btnAddSaleBook.clicked.connect(self.not_implemented)
        if hasattr(self.ui, "comboSaleCustomer"):
            self.ui.comboSaleCustomer.currentIndexChanged.connect(self.update_sale_customer_info)
        if hasattr(self.ui, "comboSaleBook"):
            self.ui.comboSaleBook.currentIndexChanged.connect(self.update_sale_book_info)
        if hasattr(self.ui, "spinSaleQuantity"):
            self.ui.spinSaleQuantity.valueChanged.connect(self.update_sale_amount)
        if hasattr(self.ui, "comboInvoiceCustomer"):
            self.ui.comboInvoiceCustomer.currentIndexChanged.connect(self.load_sale_invoices)
        if hasattr(self.ui, "dateSaleFrom"):
            self.ui.dateSaleFrom.dateChanged.connect(self.load_sale_invoices)
        if hasattr(self.ui, "dateSaleTo"):
            self.ui.dateSaleTo.dateChanged.connect(self.load_sale_invoices)
        if hasattr(self.ui, "btnViewInvoiceDetails"):
            self.ui.btnViewInvoiceDetails.clicked.connect(self.show_invoice_details)
        if hasattr(self.ui, "btnDeleteCustomer"):
            self.ui.btnDeleteCustomer.clicked.connect(self.delete_customer)
        if hasattr(self.ui, "btnUpdateCustomer"):
            self.ui.btnUpdateCustomer.clicked.connect(self.edit_customer)
        if hasattr(self.ui, "btnSearchCustomer"):
            self.ui.btnSearchCustomer.clicked.connect(self.search_customer)
        if hasattr(self.ui, "btnAddCustomer"):
            self.ui.btnAddCustomer.clicked.connect(self.add_customer)
        if hasattr(self.ui, "btnClearCustomer"):
            self.ui.btnClearCustomer.clicked.connect(self.clear_customer_form)
        if hasattr(self.ui, "btnLoadDetail"):
            self.ui.btnLoadDetail.clicked.connect(self.reload_all)
        if hasattr(self.ui, "btnViewLoad"):
            self.ui.btnViewLoad.clicked.connect(self.reload_all)
        if hasattr(self.ui, "btnStatistic"):
            self.ui.btnStatistic.clicked.connect(self.load_statistics)
        if hasattr(self.ui, "tableCustomers_2"):
            self.ui.tableCustomers_2.itemSelectionChanged.connect(self.load_selected_customer)

        if hasattr(self.ui, "btnSearchStaff"):
            self.ui.btnSearchStaff.clicked.connect(self.search_staff)
        if hasattr(self.ui, "btnAddStaff"):
            self.ui.btnAddStaff.clicked.connect(self.add_staff)
        if hasattr(self.ui, "btnEditStaff"):
            self.ui.btnEditStaff.clicked.connect(self.edit_staff)
        if hasattr(self.ui, "btnLockStaff"):
            self.ui.btnLockStaff.clicked.connect(self.lock_staff)
        if hasattr(self.ui, "btnDeleteStaff"):
            self.ui.btnDeleteStaff.clicked.connect(self.delete_staff)
        if hasattr(self.ui, "btnRefreshStaff"):
            self.ui.btnRefreshStaff.clicked.connect(self.refresh_staff)
        if hasattr(self.ui, "tableStaff"):
            self.ui.tableStaff.itemSelectionChanged.connect(self.load_selected_staff)

    def load_books(self, keyword=""):
        if not hasattr(self.ui, "tableBooks_2"):
            return

        data = self.controller.get_books(keyword)
        self.ui.tableBooks_2.setRowCount(0)

        for row_index, book in enumerate(data):
            self.ui.tableBooks_2.insertRow(row_index)
            item = QTableWidgetItem(str(book["id"]))
            item.setData(Qt.ItemDataRole.UserRole, book["id"])
            self.ui.tableBooks_2.setItem(row_index, 0, item)
            self.ui.tableBooks_2.setItem(row_index, 1, QTableWidgetItem(str(book["title"])))
            self.ui.tableBooks_2.setItem(row_index, 2, QTableWidgetItem(str(book["author"])))
            self.ui.tableBooks_2.setItem(row_index, 3, QTableWidgetItem(str(book["category"])))
            self.ui.tableBooks_2.setItem(row_index, 4, QTableWidgetItem(str(book["publisher"])))
            self.ui.tableBooks_2.setItem(row_index, 5, QTableWidgetItem(str(book["price"])))
            self.ui.tableBooks_2.setItem(row_index, 6, QTableWidgetItem(str(book["rental_price"])))
            self.ui.tableBooks_2.setItem(row_index, 7, QTableWidgetItem(str(book["quantity"])))
            year_value = book["year"] if "year" in book.keys() else None
            self.ui.tableBooks_2.setItem(row_index, 8, QTableWidgetItem(str(year_value) if year_value is not None else ""))

        if self.ui.tableBooks_2.rowCount() > 0:
            self.ui.tableBooks_2.selectRow(0)
            self.load_selected_book()

        if hasattr(self.ui, "comboSaleBook"):
            self.load_sale_books()
        if hasattr(self.ui, "comboRentBook"):
            self.load_rental_books()

    def load_categories(self):
        """Load categories into the combobox"""
        if not hasattr(self.ui, "txtCategory"):
            return
        try:
            from models.category_model import CategoryModel
            db = self.db
            category_model = CategoryModel(db)
            categories = category_model.get_all_categories()
            self.ui.txtCategory.clear()
            for cat in categories:
                self.ui.txtCategory.addItem(cat["name"])
        except Exception as e:
            print(f"Error loading categories: {str(e)}")

    def clear_book_form(self):
        if hasattr(self.ui, "txtBookCode"):
            self.ui.txtBookCode.clear()
        if hasattr(self.ui, "txtBookName"):
            self.ui.txtBookName.clear()
        if hasattr(self.ui, "txtAuthor"):
            self.ui.txtAuthor.clear()
        if hasattr(self.ui, "txtCategory"):
            self.ui.txtCategory.setCurrentIndex(0)
        if hasattr(self.ui, "txtPublisher"):
            self.ui.txtPublisher.clear()
        if hasattr(self.ui, "spinPriceSale"):
            self.ui.spinPriceSale.setValue(0)
        if hasattr(self.ui, "spinPriceRent"):
            self.ui.spinPriceRent.setValue(0)
        if hasattr(self.ui, "spinStock"):
            self.ui.spinStock.setValue(0)
        if hasattr(self.ui, "spinYear"):
            self.ui.spinYear.setValue(1900)
        if hasattr(self.ui, "txtDescription"):
            self.ui.txtDescription.clear()
        if hasattr(self.ui, "tableBooks_2"):
            self.ui.tableBooks_2.clearSelection()

    def add_book(self):
        title = self.ui.txtBookName.text().strip()
        category = self.ui.txtCategory.currentText() if hasattr(self.ui, "txtCategory") else ""
        author = self.ui.txtAuthor.text().strip()
        publisher = self.ui.txtPublisher.text().strip()
        price = self.ui.spinPriceSale.value() if hasattr(self.ui, "spinPriceSale") else 0
        rental_price = self.ui.spinPriceRent.value() if hasattr(self.ui, "spinPriceRent") else 0
        quantity = self.ui.spinStock.value() if hasattr(self.ui, "spinStock") else 0
        year = self.ui.spinYear.value() if hasattr(self.ui, "spinYear") else None
        ok, message = self.controller.add_book(
            title, category, author, publisher, price, rental_price, quantity, year
        )
        QMessageBox.information(self, "Thông báo", message)
        if ok:
            self.load_books()
            self.clear_book_form()

    def update_book(self):
        row = self.ui.tableBooks_2.currentRow() if hasattr(self.ui, "tableBooks_2") else -1
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn sách")
            return
        book_id = self.ui.tableBooks_2.item(row, 0).data(Qt.ItemDataRole.UserRole)
        title = self.ui.txtBookName.text().strip()
        category = self.ui.txtCategory.currentText() if hasattr(self.ui, "txtCategory") else ""
        author = self.ui.txtAuthor.text().strip()
        publisher = self.ui.txtPublisher.text().strip()
        price = self.ui.spinPriceSale.value() if hasattr(self.ui, "spinPriceSale") else 0
        rental_price = self.ui.spinPriceRent.value() if hasattr(self.ui, "spinPriceRent") else 0
        quantity = self.ui.spinStock.value() if hasattr(self.ui, "spinStock") else 0
        year = self.ui.spinYear.value() if hasattr(self.ui, "spinYear") else None
        ok, message = self.controller.update_book(
            book_id, title, category, author, publisher, price, rental_price, quantity, year
        )
        QMessageBox.information(self, "Thông báo", message)
        if ok:
            self.load_books()
            self.clear_book_form()

    def delete_book(self):
        row = self.ui.tableBooks_2.currentRow() if hasattr(self.ui, "tableBooks_2") else -1
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn sách")
            return
        book_id = self.ui.tableBooks_2.item(row, 0).data(Qt.ItemDataRole.UserRole)
        reply = QMessageBox.question(
            self, "Xác nhận", "Bạn có chắc muốn xóa sách này?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            ok, message = self.controller.delete_book(book_id)
            QMessageBox.information(self, "Thông báo", message)
            if ok:
                self.load_books()
                self.clear_book_form()

    def load_selected_book(self):
        row = self.ui.tableBooks_2.currentRow() if hasattr(self.ui, "tableBooks_2") else -1
        if row < 0:
            return
        book_id_item = self.ui.tableBooks_2.item(row, 0)
        book_id = book_id_item.data(Qt.ItemDataRole.UserRole) if book_id_item else None
        if hasattr(self.ui, "txtBookCode") and book_id is not None:
            self.ui.txtBookCode.setText(str(book_id))
        self.ui.txtBookName.setText(self.ui.tableBooks_2.item(row, 1).text())
        self.ui.txtAuthor.setText(self.ui.tableBooks_2.item(row, 2).text())
        if hasattr(self.ui, "txtCategory"):
            self.ui.txtCategory.setCurrentText(self.ui.tableBooks_2.item(row, 3).text())
        self.ui.txtPublisher.setText(self.ui.tableBooks_2.item(row, 4).text())
        self.ui.spinPriceSale.setValue(float(self.ui.tableBooks_2.item(row, 5).text()))
        self.ui.spinPriceRent.setValue(float(self.ui.tableBooks_2.item(row, 6).text()))
        self.ui.spinStock.setValue(int(float(self.ui.tableBooks_2.item(row, 7).text())))
        if hasattr(self.ui, "spinYear"):
            year_item = self.ui.tableBooks_2.item(row, 8)
            year_text = year_item.text().strip() if year_item else ""
            if year_text and year_text.lower() != "none":
                try:
                    self.ui.spinYear.setValue(int(float(year_text)))
                except ValueError:
                    self.ui.spinYear.setValue(1900)
            else:
                self.ui.spinYear.setValue(1900)
        if hasattr(self.ui, "txtDescription"):
            self.ui.txtDescription.clear()

    def create_rental(self):
        if not hasattr(self.ui, "comboRentCustomer") or not hasattr(self.ui, "comboRentBook"):
            return
        customer_data = self.ui.comboRentCustomer.currentData()
        book_data = self.ui.comboRentBook.currentData()
        quantity = self.ui.spinRentQuantity.value() if hasattr(self.ui, "spinRentQuantity") else 1
        days = self.ui.spinRentDays.value() if hasattr(self.ui, "spinRentDays") else 7

        if not customer_data or not book_data:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn khách hàng và truyện để thuê.")
            return

        user_id = customer_data
        items = [{"book_id": book_data, "quantity": quantity}]
        ok, message = self.controller.create_rental(user_id, items, days)
        QMessageBox.information(self, "Thông báo", message)
        if ok:
            self.load_rentals()
            self.clear_rent_form()

    def clear_rent_form(self):
        if hasattr(self.ui, "comboRentCustomer"):
            self.ui.comboRentCustomer.setCurrentIndex(0)
        if hasattr(self.ui, "comboRentBook"):
            self.ui.comboRentBook.setCurrentIndex(0)
        if hasattr(self.ui, "spinRentQuantity"):
            self.ui.spinRentQuantity.setValue(1)
        if hasattr(self.ui, "spinRentDays"):
            self.ui.spinRentDays.setValue(7)
        if hasattr(self.ui, "dateRentDate"):
            self.ui.dateRentDate.setDate(QDate.currentDate())
        if hasattr(self.ui, "lblRentTotal"):
            self.ui.lblRentTotal.setText("Tổng tiền dự kiến: 0 VNĐ")
        if hasattr(self.ui, "lblRentDueDate"):
            self.ui.lblRentDueDate.setText("Ngày trả dự kiến: -")
        if hasattr(self.ui, "lblRentStockNow"):
            self.ui.lblRentStockNow.setText("Tồn kho hiện tại: -")
        if hasattr(self.ui, "lblRentStockAfter"):
            self.ui.lblRentStockAfter.setText("Tồn kho sau khi thuê: -")
        if hasattr(self.ui, "txtRentPhone"):
            self.ui.txtRentPhone.clear()
        if hasattr(self.ui, "txtRentAddress"):
            self.ui.txtRentAddress.clear()
        if hasattr(self.ui, "txtRentPrice"):
            self.ui.txtRentPrice.clear()

    def update_rental_summary(self):
        if not hasattr(self.ui, "txtRentPrice"):
            return
        try:
            price = float(self.ui.txtRentPrice.text() or 0)
        except ValueError:
            price = 0
        quantity = self.ui.spinRentQuantity.value() if hasattr(self.ui, "spinRentQuantity") else 1
        days = self.ui.spinRentDays.value() if hasattr(self.ui, "spinRentDays") else 1
        total = price * quantity * days
        if hasattr(self.ui, "lblRentTotal"):
            self.ui.lblRentTotal.setText(f"Tổng tiền dự kiến: {int(total):,} VNĐ")
        if hasattr(self.ui, "dateRentDate") and hasattr(self.ui, "lblRentDueDate"):
            due_date = self.ui.dateRentDate.date().addDays(days).toString("dd/MM/yyyy")
            self.ui.lblRentDueDate.setText(f"Ngày trả dự kiến: {due_date}")
        if hasattr(self.ui, "lblRentStockNow") and hasattr(self.ui, "lblRentStockAfter"):
            try:
                stock_now = int(self.ui.lblRentStockNow.text().split(":")[-1].strip().split()[0])
            except Exception:
                stock_now = 0
            self.ui.lblRentStockAfter.setText(f"Tồn kho sau khi thuê: {max(stock_now - quantity, 0)}")

    def update_rent_customer_info(self, index=0):
        if not hasattr(self.ui, "comboRentCustomer"):
            return
        customer_id = self.ui.comboRentCustomer.currentData()
        if customer_id is None:
            if hasattr(self.ui, "txtRentPhone"):
                self.ui.txtRentPhone.clear()
            if hasattr(self.ui, "txtRentAddress"):
                self.ui.txtRentAddress.clear()
            return
        customer = self.controller.get_customer(customer_id)
        if customer:
            if hasattr(self.ui, "txtRentPhone"):
                self.ui.txtRentPhone.setText(str(customer["phone"] or ""))
            if hasattr(self.ui, "txtRentAddress"):
                self.ui.txtRentAddress.setText(str(customer["address"] or ""))

    def update_rent_book_info(self, index=0):
        if not hasattr(self.ui, "comboRentBook"):
            return
        book_id = self.ui.comboRentBook.currentData()
        if book_id is None:
            if hasattr(self.ui, "txtRentPrice"):
                self.ui.txtRentPrice.clear()
            if hasattr(self.ui, "lblRentStockNow"):
                self.ui.lblRentStockNow.setText("Tồn kho hiện tại: -")
            if hasattr(self.ui, "lblRentStockAfter"):
                self.ui.lblRentStockAfter.setText("Tồn kho sau khi thuê: -")
            return
        book = self.controller.get_book(book_id)
        if book:
            if hasattr(self.ui, "txtRentPrice"):
                self.ui.txtRentPrice.setText(str(book["rental_price"] or 0))
            if hasattr(self.ui, "lblRentStockNow"):
                self.ui.lblRentStockNow.setText(f"Tồn kho hiện tại: {book['quantity']}")
            try:
                quantity = self.ui.spinRentQuantity.value() if hasattr(self.ui, "spinRentQuantity") else 1
            except Exception:
                quantity = 1
            if hasattr(self.ui, "lblRentStockAfter"):
                self.ui.lblRentStockAfter.setText(f"Tồn kho sau khi thuê: {max(book['quantity'] - quantity, 0)}")
        self.update_rental_summary()

    def show_return_page(self):
        if hasattr(self.ui, "tabWidget") and hasattr(self.ui, "tab_return"):
            self.ui.tabWidget.setCurrentWidget(self.ui.tab_return)
        self.load_selected_rental()

    def load_rentals(self, keyword=""):
        if not hasattr(self.ui, "tableRentalsStaff"):
            return

        data = self.controller.get_rentals()
        self.ui.tableRentalsStaff.setRowCount(0)

        for row_index, rental in enumerate(data):
            self.ui.tableRentalsStaff.insertRow(row_index)
            rental_item = QTableWidgetItem(str(rental.get("rental_id", "")))
            rental_item.setData(Qt.ItemDataRole.UserRole, {
                "total": rental.get("total", 0),
                "return_days": rental.get("return_days", 0),
                "rent_date": rental.get("rent_date", ""),
                "return_date": rental.get("return_date", ""),
                "status": rental.get("status", "")
            })
            self.ui.tableRentalsStaff.setItem(row_index, 0, rental_item)
            self.ui.tableRentalsStaff.setItem(row_index, 1, QTableWidgetItem(str(rental.get("customer_name", ""))))
            self.ui.tableRentalsStaff.setItem(row_index, 2, QTableWidgetItem(str(rental.get("book_title", ""))))
            self.ui.tableRentalsStaff.setItem(row_index, 3, QTableWidgetItem(str(rental.get("quantity", ""))))
            self.ui.tableRentalsStaff.setItem(row_index, 4, QTableWidgetItem(str(rental.get("rent_date", ""))))
            self.ui.tableRentalsStaff.setItem(row_index, 5, QTableWidgetItem(str(rental.get("return_date", ""))))
            self.ui.tableRentalsStaff.setItem(row_index, 6, QTableWidgetItem(str(rental.get("status", ""))))

        self.load_overdue_rentals(data)

    def load_overdue_rentals(self, data=None):
        if not hasattr(self.ui, "tableOverdueRentals"):
            return

        if data is None:
            data = self.controller.get_rentals()

        self.ui.tableOverdueRentals.setRowCount(0)
        total_fine = 0
        overdue_count = 0

        for row_index, rental in enumerate(data):
            if rental.get("status", "") != "Quá hạn":
                continue

            overdue_count += 1
            rent_date = rental.get("rent_date", "")
            return_date = rental.get("return_date", "")
            days_overdue = 0
            fine_amount = 0
            if return_date and rent_date:
                try:
                    fine_amount = self.controller.calculate_rental_fine(rent_date, rental.get("return_days", 0))
                    due_date = QDate.fromString(return_date, "yyyy-MM-dd")
                    days_overdue = due_date.daysTo(QDate.currentDate())
                except Exception:
                    fine_amount = 0
                    days_overdue = 0

            total_fine += fine_amount
            row = self.ui.tableOverdueRentals.rowCount()
            self.ui.tableOverdueRentals.insertRow(row)
            self.ui.tableOverdueRentals.setItem(row, 0, QTableWidgetItem(str(rental.get("rental_id", ""))))
            self.ui.tableOverdueRentals.setItem(row, 1, QTableWidgetItem(str(rental.get("customer_name", ""))))
            self.ui.tableOverdueRentals.setItem(row, 2, QTableWidgetItem(str(rental.get("book_title", ""))))
            self.ui.tableOverdueRentals.setItem(row, 3, QTableWidgetItem(str(rent_date)))
            self.ui.tableOverdueRentals.setItem(row, 4, QTableWidgetItem(str(return_date)))
            self.ui.tableOverdueRentals.setItem(row, 5, QTableWidgetItem(str(max(days_overdue, 0))))
            self.ui.tableOverdueRentals.setItem(row, 6, QTableWidgetItem(f"{fine_amount:,} VNĐ"))

        warning_text = f"3. CẢNH BÁO QUÁ HẠN ({overdue_count} phiếu)"
        if hasattr(self.ui, "lblOverdueWarning"):
            self.ui.lblOverdueWarning.setText(warning_text)
            self.ui.lblOverdueWarning.setStyleSheet(
                "color:#b91c1c; font-weight:bold;" if overdue_count > 0 else "color:#111827;"
            )

        self.ui.lblOverdueTotal.setText(f"Tổng tiền phạt: {total_fine:,} VNĐ")

    def load_selected_rental(self):
        if not hasattr(self.ui, "tableRentalsStaff"):
            return
        row = self.ui.tableRentalsStaff.currentRow()
        if row < 0:
            return

        rental_item = self.ui.tableRentalsStaff.item(row, 0)
        if not rental_item:
            return

        rental_data = rental_item.data(Qt.ItemDataRole.UserRole) or {}
        return_date_str = rental_data.get("return_date", "")
        rent_date_str = rental_data.get("rent_date", "")
        status = rental_data.get("status", "")
        total = rental_data.get("total", 0)

        self.ui.txtReturnRentalCode.setText(self.ui.tableRentalsStaff.item(row, 0).text())
        self.ui.dateReturnActual.setDate(QDate.currentDate())

        if return_date_str:
            due_date = QDate.fromString(return_date_str, "yyyy-MM-dd")
            current = QDate.currentDate()
            if current <= due_date:
                self.ui.lblReturnEarlyLate.setText(f"Trả trước hạn: {due_date.daysTo(current) * -1} ngày")
            else:
                self.ui.lblReturnEarlyLate.setText(f"Trễ {due_date.daysTo(current)} ngày")
        else:
            self.ui.lblReturnEarlyLate.setText("Trạng thái trả: -")

        self.ui.lblReturnRentFee.setText(f"Tiền thuê: {int(total):,} VNĐ")
        fine = 0
        if status == "Quá hạn" and rent_date_str:
            fine = self.controller.calculate_rental_fine(rent_date_str, rental_data.get("return_days", 0))
        self.ui.lblReturnFine.setText(f"Tiền phạt: {int(fine):,} VNĐ")

    def search_rentals(self):
        keyword = self.ui.txtSearchRentals.text().strip().lower() if hasattr(self.ui, "txtSearchRentals") else ""
        if not hasattr(self.ui, "tableRentalsStaff"):
            return

        for row in range(self.ui.tableRentalsStaff.rowCount()):
            customer_name = self.ui.tableRentalsStaff.item(row, 1).text().lower()
            book_title = self.ui.tableRentalsStaff.item(row, 2).text().lower()
            rental_code = self.ui.tableRentalsStaff.item(row, 0).text().lower()
            visible = keyword in customer_name or keyword in book_title or keyword in rental_code
            self.ui.tableRentalsStaff.setRowHidden(row, not visible)

    def return_rental(self):
        if not hasattr(self.ui, "tableRentalsStaff"):
            return
        row = self.ui.tableRentalsStaff.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn phiếu thuê để trả.")
            return
        rental_id = int(self.ui.tableRentalsStaff.item(row, 0).text())
        ok, message = self.controller.return_rental(rental_id)
        if isinstance(message, dict):
            info = "Trả sách thành công"
        else:
            info = message
        QMessageBox.information(self, "Thông báo", info)
        if ok:
            self.load_rentals()

    def search_book(self):
        keyword = self.ui.txtSearchBook.text().strip().lower() if hasattr(self.ui, "txtSearchBook") else ""
        self.load_books(keyword)

    def filter_books(self):
        keyword = self.ui.txtSearchBook.text().strip().lower() if hasattr(self.ui, "txtSearchBook") else ""
        category = self.ui.txtCategory.currentText() if hasattr(self.ui, "txtCategory") else ""
        self.load_books(keyword)
        if category and category != "Chọn thể loại":
            for row in range(self.ui.tableBooks_2.rowCount()):
                row_category = self.ui.tableBooks_2.item(row, 3).text().lower()
                self.ui.tableBooks_2.setRowHidden(row, category.lower() not in row_category)

    def reload_all(self):
        if hasattr(self.ui, "txtSearchBook"):
            self.ui.txtSearchBook.clear()
        if hasattr(self.ui, "txtSearchCustomer"):
            self.ui.txtSearchCustomer.clear()
        if hasattr(self.ui, "txtSearchSupplier"):
            self.ui.txtSearchSupplier.clear()
        if hasattr(self.ui, "txtSearchStaff"):
            self.ui.txtSearchStaff.clear()
        if hasattr(self, "clear_customer_form"):
            self.clear_customer_form()
        self.load_categories()
        self.load_books()
        self.load_customers()
        if hasattr(self.ui, "tableStaff"):
            for row in range(self.ui.tableStaff.rowCount()):
                self.ui.tableStaff.setRowHidden(row, False)

    def open_history(self):
        row = self.ui.tableCustomers_2.currentRow() if hasattr(self.ui, "tableCustomers_2") else -1
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn khách hàng!")
            return
        user_id = self.ui.tableCustomers_2.item(row, 1).data(Qt.ItemDataRole.UserRole)
        self.history = HistoryWindow({"id": user_id})
        self.history.show()

    def search_customer(self):
        keyword = self.ui.txtSearchCustomer.text().strip().lower() if hasattr(self.ui, "txtSearchCustomer") else ""
        self.load_customers(keyword)

    def clear_customer_form(self):
        if hasattr(self.ui, "txtCustomerId"):
            self.ui.txtCustomerId.setText("")
        if hasattr(self.ui, "txtCustomerName"):
            self.ui.txtCustomerName.clear()
        if hasattr(self.ui, "txtCustomerPhone"):
            self.ui.txtCustomerPhone.clear()
        if hasattr(self.ui, "txtCustomerAddress"):
            self.ui.txtCustomerAddress.clear()
        if hasattr(self.ui, "dateBirthday"):
            self.ui.dateBirthday.setDate(self.ui.dateBirthday.minimumDate())
        if hasattr(self.ui, "comboGender"):
            self.ui.comboGender.setCurrentIndex(0)
        if hasattr(self.ui, "txtCustomerEmail"):
            self.ui.txtCustomerEmail.clear()
        if hasattr(self.ui, "txtCustomerNote"):
            self.ui.txtCustomerNote.clear()
        if hasattr(self.ui, "tableCustomers_2"):
            self.ui.tableCustomers_2.clearSelection()

    def add_customer(self):
        if not hasattr(self.ui, "txtCustomerName"):
            return
        fullname = self.ui.txtCustomerName.text().strip()
        phone = self.ui.txtCustomerPhone.text().strip()
        email = self.ui.txtCustomerEmail.text().strip()
        address = self.ui.txtCustomerAddress.text().strip() if hasattr(self.ui, "txtCustomerAddress") else ""
        birthday = self.ui.dateBirthday.date().toString("yyyy-MM-dd") if hasattr(self.ui, "dateBirthday") else ""
        gender = self.ui.comboGender.currentText() if hasattr(self.ui, "comboGender") else ""
        note = self.ui.txtCustomerNote.toPlainText().strip() if hasattr(self.ui, "txtCustomerNote") else ""

        if not fullname or not phone or not email:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ Họ tên, SĐT và Email.")
            return

        ok, message = self.controller.add_customer(fullname, phone, email, address, birthday, gender, note)
        QMessageBox.information(self, "Thông báo", message)
        if ok:
            self.load_customers()
            self.clear_customer_form()

    def delete_customer(self):
        row = self.ui.tableCustomers_2.currentRow() if hasattr(self.ui, "tableCustomers_2") else -1
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn khách hàng!")
            return
        user_id = self.ui.tableCustomers_2.item(row, 1).data(Qt.ItemDataRole.UserRole)
        reply = QMessageBox.question(
            self, "Xác nhận", "Bạn có chắc muốn xóa khách hàng này?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            ok, message = self.controller.delete_customer(user_id)
            QMessageBox.information(self, "Thông báo", message)
            if ok:
                self.load_customers()
                self.clear_customer_form()

    def edit_customer(self):
        row = self.ui.tableCustomers_2.currentRow() if hasattr(self.ui, "tableCustomers_2") else -1
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn khách hàng!")
            return
        user_id = self.ui.tableCustomers_2.item(row, 1).data(Qt.ItemDataRole.UserRole)
        fullname = self.ui.txtCustomerName.text().strip() if hasattr(self.ui, "txtCustomerName") else ""
        phone = self.ui.txtCustomerPhone.text().strip() if hasattr(self.ui, "txtCustomerPhone") else ""
        email = self.ui.txtCustomerEmail.text().strip() if hasattr(self.ui, "txtCustomerEmail") else ""
        address = self.ui.txtCustomerAddress.text().strip() if hasattr(self.ui, "txtCustomerAddress") else ""
        birthday = self.ui.dateBirthday.date().toString("yyyy-MM-dd") if hasattr(self.ui, "dateBirthday") else ""
        gender = self.ui.comboGender.currentText() if hasattr(self.ui, "comboGender") else ""
        note = self.ui.txtCustomerNote.toPlainText().strip() if hasattr(self.ui, "txtCustomerNote") else ""

        if not fullname or not phone or not email:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ Họ tên, SĐT và Email.")
            return

        user_data = self.controller.get_customer(user_id)
        is_locked = user_data["is_locked"] if user_data else 0
        ok, message = self.controller.update_customer(
            user_id,
            fullname,
            phone,
            email,
            is_locked,
            address,
            birthday,
            gender,
            note
        )
        QMessageBox.information(self, "Thông báo", message)
        if ok:
            self.load_customers()

    def load_selected_customer(self):
        row = self.ui.tableCustomers_2.currentRow() if hasattr(self.ui, "tableCustomers_2") else -1
        if row < 0:
            return
        user_id = self.ui.tableCustomers_2.item(row, 1).data(Qt.ItemDataRole.UserRole)
        user = self.controller.get_customer(user_id)
        if not user:
            return
        self.ui.txtCustomerId.setText(f"KH{int(user_id):03d}")
        self.ui.txtCustomerName.setText(user["fullname"] if user["fullname"] else "")
        self.ui.txtCustomerPhone.setText(user["phone"] if user["phone"] else "")
        self.ui.txtCustomerEmail.setText(user["email"] if user["email"] else "")
        self.ui.txtCustomerAddress.setText(user["address"] if user["address"] else "")
        if user["birthday"]:
            self.ui.dateBirthday.setDate(QDate.fromString(user["birthday"], "yyyy-MM-dd"))
        else:
            self.ui.dateBirthday.setDate(self.ui.dateBirthday.minimumDate())
        self.ui.comboGender.setCurrentText(user["gender"] if user["gender"] else "Nam")
        self.ui.txtCustomerNote.setPlainText(user["note"] if user["note"] else "")

    def load_selected_staff(self):
        row = self.ui.tableStaff.currentRow() if hasattr(self.ui, "tableStaff") else -1
        if row < 0:
            return
        name = self.ui.tableStaff.item(row, 0).text()
        email = self.ui.tableStaff.item(row, 1).text()
        phone = self.ui.tableStaff.item(row, 2).text()
        role = self.ui.tableStaff.item(row, 3).text()
        status = self.ui.tableStaff.item(row, 5).text()
        self.ui.lblStaffName.setText(name)
        self.ui.lblStaffRole.setText(role)
        self.ui.lblInfo.setText(f"Email: {email}\n\nSĐT: {phone}\n\nTrạng thái: {status}")

    def search_staff(self):
        keyword = self.ui.txtSearchStaff.text().strip().lower() if hasattr(self.ui, "txtSearchStaff") else ""
        role = self.ui.comboRole.currentText() if hasattr(self.ui, "comboRole") else "Tất cả chức vụ"
        status = self.ui.comboStatus.currentText() if hasattr(self.ui, "comboStatus") else "Tất cả trạng thái"
        for row in range(self.ui.tableStaff.rowCount()):
            name = self.ui.tableStaff.item(row, 0).text().lower()
            role_value = self.ui.tableStaff.item(row, 3).text()
            status_value = self.ui.tableStaff.item(row, 5).text()
            visible = True
            if keyword and keyword not in name:
                visible = False
            if role != "Tất cả chức vụ" and role_value != role:
                visible = False
            if status != "Tất cả trạng thái" and status_value != status:
                visible = False
            self.ui.tableStaff.setRowHidden(row, not visible)

    def refresh_staff(self):
        if hasattr(self.ui, "txtSearchStaff"):
            self.ui.txtSearchStaff.clear()
        if hasattr(self.ui, "comboRole"):
            self.ui.comboRole.setCurrentIndex(0)
        if hasattr(self.ui, "comboStatus"):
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
        combo_role = QComboBox()
        combo_role.addItems(["Quản lý", "Nhân viên", "Kế toán"])
        txt_salary = QLineEdit()
        combo_status = QComboBox()
        combo_status.addItems(["Hoạt động", "Tạm khóa", "Nghỉ việc"])
        form.addRow("Họ tên:", txt_name)
        form.addRow("Email:", txt_email)
        form.addRow("SĐT:", txt_phone)
        form.addRow("Chức vụ:", combo_role)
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
        if not txt_name.text().strip() or not txt_email.text().strip() or not txt_phone.text().strip() or not txt_salary.text().strip():
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ thông tin nhân viên.")
            return
        try:
            salary_value = self.parse_vnd(txt_salary.text().strip())
        except ValueError:
            QMessageBox.warning(self, "Lỗi", "Lương phải là số.")
            return
        row = self.ui.tableStaff.rowCount()
        self.ui.tableStaff.insertRow(row)
        values = [
            txt_name.text().strip(),
            txt_email.text().strip(),
            txt_phone.text().strip(),
            combo_role.currentText(),
            self.format_vnd(salary_value),
            combo_status.currentText()
        ]
        for col, value in enumerate(values):
            item = QTableWidgetItem(value)
            if col == 5:
                if value == "Hoạt động":
                    item.setForeground(Qt.GlobalColor.green)
                elif value == "Tạm khóa":
                    item.setForeground(Qt.GlobalColor.darkYellow)
                elif value == "Nghỉ việc":
                    item.setForeground(Qt.GlobalColor.red)
            self.ui.tableStaff.setItem(row, col, item)
        self.ui.tableStaff.selectRow(row)
        self.load_selected_staff()

    def edit_staff(self):
        row = self.ui.tableStaff.currentRow() if hasattr(self.ui, "tableStaff") else -1
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn nhân viên!")
            return
        dialog = QDialog(self)
        dialog.setWindowTitle("Sửa nhân viên")
        dialog.setMinimumWidth(380)
        form = QFormLayout()
        txt_name = QLineEdit(self.ui.tableStaff.item(row, 0).text())
        txt_email = QLineEdit(self.ui.tableStaff.item(row, 1).text())
        txt_phone = QLineEdit(self.ui.tableStaff.item(row, 2).text())
        combo_role = QComboBox()
        combo_role.addItems(["Quản lý", "Nhân viên", "Kế toán"])
        combo_role.setCurrentText(self.ui.tableStaff.item(row, 3).text())
        txt_salary = QLineEdit(self.ui.tableStaff.item(row, 4).text())
        combo_status = QComboBox()
        combo_status.addItems(["Hoạt động", "Tạm khóa", "Nghỉ việc"])
        combo_status.setCurrentText(self.ui.tableStaff.item(row, 5).text())
        form.addRow("Họ tên:", txt_name)
        form.addRow("Email:", txt_email)
        form.addRow("SĐT:", txt_phone)
        form.addRow("Chức vụ:", combo_role)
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
        try:
            salary_value = self.parse_vnd(txt_salary.text().strip())
        except ValueError:
            QMessageBox.warning(self, "Lỗi", "Lương phải là số.")
            return
        self.ui.tableStaff.item(row, 0).setText(txt_name.text())
        self.ui.tableStaff.item(row, 1).setText(txt_email.text())
        self.ui.tableStaff.item(row, 2).setText(txt_phone.text())
        self.ui.tableStaff.item(row, 3).setText(combo_role.currentText())
        self.ui.tableStaff.item(row, 4).setText(self.format_vnd(salary_value))
        self.ui.tableStaff.item(row, 5).setText(combo_status.currentText())
        self.load_selected_staff()

    def lock_staff(self):
        row = self.ui.tableStaff.currentRow() if hasattr(self.ui, "tableStaff") else -1
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn nhân viên!")
            return
        item = self.ui.tableStaff.item(row, 5)
        current = item.text()
        if current == "Hoạt động":
            item.setText("Tạm khóa")
            item.setForeground(Qt.GlobalColor.darkYellow)
        elif current == "Tạm khóa":
            item.setText("Hoạt động")
            item.setForeground(Qt.GlobalColor.green)
        else:
            QMessageBox.information(self, "Thông báo", "Không thể thay đổi trạng thái nhân viên đã nghỉ việc.")

    def delete_staff(self):
        row = self.ui.tableStaff.currentRow() if hasattr(self.ui, "tableStaff") else -1
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn nhân viên!")
            return
        name = self.ui.tableStaff.item(row, 0).text()
        reply = QMessageBox.question(
            self, "Xác nhận", f"Xóa nhân viên '{name}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.ui.tableStaff.removeRow(row)

    # ================= CUSTOMERS =================

    def load_customers(self, keyword=""):
        if not hasattr(self.ui, "tableCustomers_2"):
            return

        data = self.controller.get_customers(keyword)
        self.ui.tableCustomers_2.setRowCount(0)

        for row_index, user in enumerate(data):
            self.ui.tableCustomers_2.insertRow(row_index)

            def get_field(item, key, default=""):
                try:
                    return item[key]
                except Exception:
                    try:
                        return item.get(key, default)
                    except Exception:
                        return default

            user_id = get_field(user, "id", "")
            code = f"KH{int(user_id):03d}" if str(user_id).isdigit() else ""
            code_item = QTableWidgetItem(code)
            name_item = QTableWidgetItem(str(get_field(user, "fullname", "")))
            name_item.setData(Qt.ItemDataRole.UserRole, user_id)

            self.ui.tableCustomers_2.setItem(row_index, 0, code_item)
            self.ui.tableCustomers_2.setItem(row_index, 1, name_item)
            self.ui.tableCustomers_2.setItem(row_index, 2, QTableWidgetItem(str(get_field(user, "phone", ""))))
            self.ui.tableCustomers_2.setItem(row_index, 3, QTableWidgetItem(str(get_field(user, "address", ""))))
            self.ui.tableCustomers_2.setItem(row_index, 4, QTableWidgetItem(str(get_field(user, "birthday", ""))))
            self.ui.tableCustomers_2.setItem(row_index, 5, QTableWidgetItem(str(get_field(user, "gender", ""))))
            self.ui.tableCustomers_2.setItem(row_index, 6, QTableWidgetItem(str(get_field(user, "email", ""))))

        if hasattr(self.ui, "lblCustomerCount"):
            self.ui.lblCustomerCount.setText(f"Tổng số khách hàng: {len(data)}")

        if hasattr(self.ui, "comboSaleCustomer"):
            self.load_sale_customers()
        if hasattr(self.ui, "comboRentCustomer"):
            self.load_rental_customers()
        if hasattr(self.ui, "comboInvoiceCustomer"):
            self.load_invoice_customers()
            self.load_sale_invoices()

    def load_invoice_customers(self):
        if not hasattr(self.ui, "comboInvoiceCustomer"):
            return
        self.ui.comboInvoiceCustomer.clear()
        self.ui.comboInvoiceCustomer.addItem("Tất cả", None)
        customers = self.controller.get_customers()
        for customer in customers:
            try:
                customer_id = customer["id"]
                customer_name = customer["fullname"]
            except Exception:
                customer_id = None
                customer_name = ""
            if customer_id is not None:
                self.ui.comboInvoiceCustomer.addItem(str(customer_name), customer_id)

    def load_sale_customers(self):
        if not hasattr(self.ui, "comboSaleCustomer"):
            return
        self.ui.comboSaleCustomer.clear()
        self.ui.comboSaleCustomer.addItem("Chọn khách hàng", None)
        customers = self.controller.get_customers()
        for customer in customers:
            customer_id = customer["id"] if "id" in customer.keys() else None
            customer_name = customer["fullname"] if "fullname" in customer.keys() else ""
            if customer_id is not None:
                code = f"KH{int(customer_id):03d}"
                self.ui.comboSaleCustomer.addItem(f"{code} - {customer_name}", customer_id)

    def load_sale_books(self):
        if not hasattr(self.ui, "comboSaleBook"):
            return
        self.ui.comboSaleBook.clear()
        self.ui.comboSaleBook.addItem("Chọn truyện", None)
        books = self.controller.get_books()
        for book in books:
            book_id = book["id"] if "id" in book.keys() else None
            book_title = book["title"] if "title" in book.keys() else ""
            if book_id is not None:
                code = f"TR{int(book_id):03d}"
                self.ui.comboSaleBook.addItem(f"{code} - {book_title}", book_id)

    def load_rental_books(self):
        if not hasattr(self.ui, "comboRentBook"):
            return
        self.ui.comboRentBook.clear()
        self.ui.comboRentBook.addItem("Chọn truyện", None)
        books = self.controller.get_books()
        for book in books:
            book_id = book["id"] if "id" in book.keys() else None
            book_title = book["title"] if "title" in book.keys() else ""
            if book_id is not None:
                code = f"TR{int(book_id):03d}"
                self.ui.comboRentBook.addItem(f"{code} - {book_title}", book_id)

    def load_rental_customers(self):
        if not hasattr(self.ui, "comboRentCustomer"):
            return
        self.ui.comboRentCustomer.clear()
        self.ui.comboRentCustomer.addItem("Chọn khách hàng", None)
        customers = self.controller.get_customers()
        for customer in customers:
            customer_id = customer["id"] if "id" in customer.keys() else None
            customer_name = customer["fullname"] if "fullname" in customer.keys() else ""
            if customer_id is not None:
                code = f"KH{int(customer_id):03d}"
                self.ui.comboRentCustomer.addItem(f"{code} - {customer_name}", customer_id)

    def update_sale_customer_info(self, index=0):
        if not hasattr(self.ui, "comboSaleCustomer"):
            return
        customer_id = self.ui.comboSaleCustomer.currentData()
        if customer_id is None:
            if hasattr(self.ui, "txtSalePhone"):
                self.ui.txtSalePhone.clear()
            if hasattr(self.ui, "txtSaleAddress"):
                self.ui.txtSaleAddress.clear()
            return
        customer = self.controller.get_customer(customer_id)
        if customer:
            if hasattr(self.ui, "txtSalePhone"):
                self.ui.txtSalePhone.setText(str(customer["phone"] or ""))
            if hasattr(self.ui, "txtSaleAddress"):
                self.ui.txtSaleAddress.setText(str(customer["address"] or ""))

    def update_sale_book_info(self, index=0):
        if not hasattr(self.ui, "comboSaleBook"):
            return
        book_id = self.ui.comboSaleBook.currentData()
        if book_id is None:
            if hasattr(self.ui, "txtSaleBookName"):
                self.ui.txtSaleBookName.clear()
            if hasattr(self.ui, "txtSalePrice"):
                self.ui.txtSalePrice.clear()
            if hasattr(self.ui, "lblSaleStockValue"):
                self.ui.lblSaleStockValue.setText("0")
            self.update_sale_amount()
            return
        book = self.controller.get_book(book_id)
        if book:
            if hasattr(self.ui, "txtSaleBookName"):
                self.ui.txtSaleBookName.setText(str(book["title"] or ""))
            if hasattr(self.ui, "txtSalePrice"):
                self.ui.txtSalePrice.setText(str(book["price"] or "0"))
            if hasattr(self.ui, "lblSaleStockValue"):
                self.ui.lblSaleStockValue.setText(str(book["quantity"] or "0"))
        self.update_sale_amount()

    def update_sale_amount(self):
        if not hasattr(self.ui, "txtSalePrice") or not hasattr(self.ui, "spinSaleQuantity"):
            return
        try:
            price = float(self.ui.txtSalePrice.text() or 0)
        except ValueError:
            price = 0
        quantity = self.ui.spinSaleQuantity.value() if hasattr(self.ui, "spinSaleQuantity") else 1
        total = price * quantity
        if hasattr(self.ui, "txtSaleAmount"):
            self.ui.txtSaleAmount.setText(str(int(total) if total.is_integer() else f"{total:.2f}"))

    def load_sale_invoices(self):
        if not hasattr(self.ui, "tableSaleInvoices"):
            return

        start_date = self.ui.dateSaleFrom.date().toString("yyyy-MM-dd") if hasattr(self.ui, "dateSaleFrom") else None
        end_date = self.ui.dateSaleTo.date().toString("yyyy-MM-dd") if hasattr(self.ui, "dateSaleTo") else None
        customer_id = None
        if hasattr(self.ui, "comboInvoiceCustomer"):
            customer_id = self.ui.comboInvoiceCustomer.currentData()

        sales = self.controller.get_sales(start_date, end_date, customer_id)
        self.ui.tableSaleInvoices.setRowCount(0)

        for row_index, sale in enumerate(sales):
            self.ui.tableSaleInvoices.insertRow(row_index)

            sale_id = sale["sale_id"] if "sale_id" in sale.keys() else sale[0]
            created_at = sale["created_at"] if "created_at" in sale.keys() else sale[1]
            customer_name = sale["customer_name"] if "customer_name" in sale.keys() else sale[3]
            total = sale["total"] if "total" in sale.keys() else sale[2]

            sale_id_item = QTableWidgetItem(str(sale_id))
            sale_id_item.setData(Qt.ItemDataRole.UserRole, sale_id)
            created_item = QTableWidgetItem(str(created_at))
            customer_item = QTableWidgetItem(str(customer_name or "-"))
            total_item = QTableWidgetItem(str(total))

            self.ui.tableSaleInvoices.setItem(row_index, 0, sale_id_item)
            self.ui.tableSaleInvoices.setItem(row_index, 1, created_item)
            self.ui.tableSaleInvoices.setItem(row_index, 2, customer_item)
            self.ui.tableSaleInvoices.setItem(row_index, 3, total_item)

        if hasattr(self.ui, "lblInvoiceCount"):
            self.ui.lblInvoiceCount.setText(f"Tổng số hóa đơn: {len(sales)}")

    def show_invoice_details(self):
        if not hasattr(self.ui, "tableSaleInvoices"):
            return
        row = self.ui.tableSaleInvoices.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn hóa đơn để xem chi tiết.")
            return

        sale_id_item = self.ui.tableSaleInvoices.item(row, 0)
        if not sale_id_item:
            QMessageBox.warning(self, "Lỗi", "Không xác định được mã hóa đơn.")
            return

        sale_id = sale_id_item.data(Qt.ItemDataRole.UserRole) or int(sale_id_item.text())
        details = self.controller.get_sale_details(sale_id)
        if not details:
            QMessageBox.information(self, "Thông báo", "Không tìm thấy chi tiết hóa đơn.")
            return

        dialog = QDialog(self)
        dialog.setWindowTitle(f"Chi tiết hóa đơn #{sale_id}")
        dialog.setMinimumWidth(600)

        table = QTableWidget(dialog)
        table.setColumnCount(5)
        table.setHorizontalHeaderLabels(["Mã truyện", "Tên truyện", "Đơn giá", "Số lượng", "Thành tiền"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        table.setRowCount(0)

        total_amount = 0
        for index, item in enumerate(details):
            table.insertRow(index)
            try:
                book_id = item["book_id"]
                book_title = item["book_title"]
                price = item["price"]
                quantity = item["quantity"]
                total_line = item["total_price"]
            except Exception:
                book_id = item[2] if len(item) > 2 else ""
                book_title = item[3] if len(item) > 3 else ""
                price = item[4] if len(item) > 4 else ""
                quantity = item[5] if len(item) > 5 else ""
                total_line = item[6] if len(item) > 6 else ""

            table.setItem(index, 0, QTableWidgetItem(str(book_id)))
            table.setItem(index, 1, QTableWidgetItem(str(book_title)))
            table.setItem(index, 2, QTableWidgetItem(str(price)))
            table.setItem(index, 3, QTableWidgetItem(str(quantity)))
            table.setItem(index, 4, QTableWidgetItem(str(total_line)))
            total_amount += float(total_line)

        label = QLabel(f"Tổng thành tiền: {total_amount}")
        label.setStyleSheet("font-weight:bold; margin-top: 10px;")
        layout = QVBoxLayout(dialog)
        layout.addWidget(table)
        layout.addWidget(label)

        dialog.exec()

    def create_invoice(self):
        if not hasattr(self.ui, "comboSaleCustomer") or not hasattr(self.ui, "comboSaleBook"):
            QMessageBox.warning(self, "Lỗi", "Không thể tạo hóa đơn do thiếu dữ liệu giao diện.")
            return

        customer_id = self.ui.comboSaleCustomer.currentData()
        book_id = self.ui.comboSaleBook.currentData()
        quantity = self.ui.spinSaleQuantity.value() if hasattr(self.ui, "spinSaleQuantity") else 0

        if customer_id is None:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn khách hàng.")
            return
        if book_id is None:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn truyện.")
            return
        if quantity <= 0:
            QMessageBox.warning(self, "Lỗi", "Số lượng phải lớn hơn 0.")
            return

        book = self.controller.get_book(book_id)
        if not book:
            QMessageBox.warning(self, "Lỗi", "Truyện không tồn tại.")
            return

        stock = int(book["quantity"] or 0)
        if quantity > stock:
            QMessageBox.warning(self, "Lỗi", f"Không đủ tồn kho ({stock}).")
            return

        success, message = self.controller.create_sale(customer_id, [(book_id, quantity)], "CASH", None, 0)
        if success:
            QMessageBox.information(self, "Thành công", "Tạo hóa đơn thành công.")
            self.load_books()
            self.load_sale_invoices()
            self.reset_sale_form()
        else:
            QMessageBox.warning(self, "Lỗi", str(message))

    def print_selected_invoice(self):
        if not hasattr(self.ui, "tableSaleInvoices"):
            return
        row = self.ui.tableSaleInvoices.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Lỗi", "Vui lòng chọn hóa đơn để in.")
            return
        sale_id_item = self.ui.tableSaleInvoices.item(row, 0)
        if not sale_id_item:
            QMessageBox.warning(self, "Lỗi", "Không xác định được mã hóa đơn.")
            return
        sale_id = sale_id_item.data(Qt.ItemDataRole.UserRole) or int(sale_id_item.text())

        sale_info = self.controller.get_sale(sale_id)
        details = self.controller.get_sale_details(sale_id)
        if not sale_info:
            QMessageBox.warning(self, "Lỗi", "Không tìm thấy thông tin hóa đơn.")
            return
        if not details:
            QMessageBox.warning(self, "Lỗi", "Không tìm thấy chi tiết hóa đơn.")
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Lưu hóa đơn ra Excel",
            f"Invoice_{sale_id}.xlsx",
            "Excel Files (*.xlsx)"
        )
        if not file_path:
            return

        if not file_path.lower().endswith(".xlsx"):
            file_path += ".xlsx"

        try:
            self.export_invoice_to_excel(sale_info, details, file_path)
            QMessageBox.information(self, "Hoàn tất", f"Đã xuất hóa đơn ra Excel:\n{file_path}")
        except Exception as e:
            QMessageBox.critical(self, "Lỗi", f"Không xuất được Excel:\n{e}")

    def export_invoice_to_excel(self, sale_info, details, file_path):
        if hasattr(sale_info, "keys") and not isinstance(sale_info, dict):
            sale_info = dict(sale_info)
        details = [dict(item) if hasattr(item, "keys") and not isinstance(item, dict) else item for item in details]

        def col_name(index):
            name = ""
            while index >= 0:
                name = chr((index % 26) + 65) + name
                index = index // 26 - 1
            return name

        def is_number(value):
            if isinstance(value, (int, float)):
                return True
            if isinstance(value, str):
                try:
                    float(value.replace(',', ''))
                    return True
                except ValueError:
                    return False
            return False

        rows = [
            ["Hóa đơn:", sale_info.get("sale_id", "")],
            ["Ngày:", sale_info.get("created_at", "")],
            ["Khách hàng:", sale_info.get("customer_name", "-")],
            ["Điện thoại:", sale_info.get("customer_phone", "-")],
            ["Địa chỉ:", sale_info.get("customer_address", "-")],
            ["Tổng tiền:", sale_info.get("total", "")],
            [],
            ["Mã truyện", "Tên truyện", "Đơn giá", "Số lượng", "Thành tiền"],
        ]

        for item in details:
            try:
                book_id = item["book_id"]
                book_title = item["book_title"]
                price = item["price"]
                quantity = item["quantity"]
                total_line = item["total_price"]
            except Exception:
                book_id = item[2] if len(item) > 2 else ""
                book_title = item[3] if len(item) > 3 else ""
                price = item[4] if len(item) > 4 else ""
                quantity = item[5] if len(item) > 5 else ""
                total_line = item[6] if len(item) > 6 else ""
            rows.append([book_id, book_title, price, quantity, total_line])

        total_amount = sum(float(item["total_price"]) if isinstance(item, dict) else float(item[6]) for item in details)
        rows.append([])
        rows.append(["", "", "", "Tổng thành tiền:", total_amount])

        sheet_rows = []
        for row_index, row in enumerate(rows, start=1):
            cells = []
            for col_index, value in enumerate(row):
                if value is None or value == "":
                    continue
                ref = f"{col_name(col_index)}{row_index}"
                if is_number(value) and str(value).strip() != "":
                    numeric = float(str(value).replace(',', ''))
                    if numeric.is_integer():
                        numeric = int(numeric)
                    cells.append(f'<c r="{ref}"><v>{numeric}</v></c>')
                else:
                    cells.append(
                        f'<c r="{ref}" t="inlineStr"><is><t>{escape(str(value))}</t></is></c>'
                    )
            if cells:
                sheet_rows.append(f'<row r="{row_index}">' + ''.join(cells) + '</row>')

        worksheet_xml = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            '<sheetData>' + ''.join(sheet_rows) + '</sheetData>'
            '</worksheet>'
        )

        workbook_xml = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            '<sheets><sheet name="Invoice" sheetId="1" r:id="rId1"/></sheets>'
            '</workbook>'
        )

        workbook_rels_xml = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>'
            '</Relationships>'
        )

        content_types_xml = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
            '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
            '</Types>'
        )

        rels_xml = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
            '</Relationships>'
        )

        with zipfile.ZipFile(file_path, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
            archive.writestr('[Content_Types].xml', content_types_xml)
            archive.writestr('_rels/.rels', rels_xml)
            archive.writestr('xl/workbook.xml', workbook_xml)
            archive.writestr('xl/_rels/workbook.xml.rels', workbook_rels_xml)
            archive.writestr('xl/worksheets/sheet1.xml', worksheet_xml)

    def reset_sale_form(self):
        if hasattr(self.ui, "comboSaleCustomer"):
            self.ui.comboSaleCustomer.setCurrentIndex(0)
        if hasattr(self.ui, "txtSalePhone"):
            self.ui.txtSalePhone.clear()
        if hasattr(self.ui, "txtSaleAddress"):
            self.ui.txtSaleAddress.clear()
        if hasattr(self.ui, "comboSaleBook"):
            self.ui.comboSaleBook.setCurrentIndex(0)
        if hasattr(self.ui, "txtSaleBookName"):
            self.ui.txtSaleBookName.clear()
        if hasattr(self.ui, "txtSalePrice"):
            self.ui.txtSalePrice.clear()
        if hasattr(self.ui, "lblSaleStockValue"):
            self.ui.lblSaleStockValue.setText("0")
        if hasattr(self.ui, "spinSaleQuantity"):
            self.ui.spinSaleQuantity.setValue(1)
        if hasattr(self.ui, "txtSaleAmount"):
            self.ui.txtSaleAmount.clear()
        if hasattr(self.ui, "txtSaleNote"):
            self.ui.txtSaleNote.clear()

    def not_implemented(self):
        QMessageBox.information(self, "Thông báo", "Chức năng này chưa có trong bản hiện tại.")

    def load_statistics(self):
        """Load revenue statistics based on selected date range and period"""
        if not hasattr(self.ui, "comboRevenueType") or not hasattr(self.ui, "dateFrom"):
            return
        
        # Get selected period type
        period_type = self.ui.comboRevenueType.currentText()
        
        # Get date range
        start_date = self.ui.dateFrom.date().toString("yyyy-MM-dd") if hasattr(self.ui, "dateFrom") else None
        end_date = self.ui.dateTo.date().toString("yyyy-MM-dd") if hasattr(self.ui, "dateTo") else None
        
        # Call controller to get revenue data
        stats = self.controller.get_revenue_statistics(start_date, end_date, period_type)
        
        # Load table data
        if hasattr(self.ui, "tableRevenue"):
            self.ui.tableRevenue.setRowCount(0)
            
            # Update table headers based on period
            period_type = self.ui.comboRevenueType.currentText() if hasattr(self.ui, "comboRevenueType") else "Doanh thu theo ngày"
            if period_type == "Doanh thu theo tháng":
                headers = [
                    "STT",
                    "Tháng",
                    "Số hóa đơn",
                    "Doanh thu bán",
                    "Doanh thu thuê",
                    "Tổng doanh thu"
                ]
            elif period_type == "Doanh thu theo năm":
                headers = [
                    "STT",
                    "Năm",
                    "Số hóa đơn",
                    "Doanh thu bán",
                    "Doanh thu thuê",
                    "Tổng doanh thu"
                ]
            else:
                headers = [
                    "STT",
                    "Ngày",
                    "Số hóa đơn",
                    "Doanh thu bán",
                    "Doanh thu thuê",
                    "Tổng doanh thu"
                ]
            
            self.ui.tableRevenue.setHorizontalHeaderLabels(headers)
            
            all_data = []
            for row in stats["sales"]:
                all_data.append({
                    "date": row["date"],
                    "bill_count": row["bill_count"],
                    "sale_revenue": row["revenue"],
                    "rental_revenue": 0,
                    "total_revenue": row["revenue"]
                })
            
            for row in stats["rentals"]:
                found = False
                for data in all_data:
                    if data["date"] == row["date"]:
                        data["rental_revenue"] = row["revenue"]
                        data["total_revenue"] += row["revenue"]
                        found = True
                        break
                if not found:
                    all_data.append({
                        "date": row["date"],
                        "bill_count": 0,
                        "sale_revenue": 0,
                        "rental_revenue": row["revenue"],
                        "total_revenue": row["revenue"]
                    })
            
            for row_index, data in enumerate(all_data):
                self.ui.tableRevenue.insertRow(row_index)
                
                stt_item = QTableWidgetItem(str(row_index + 1))
                date_item = QTableWidgetItem(str(data["date"]))
                bill_item = QTableWidgetItem(str(data["bill_count"]))
                sale_rev_item = QTableWidgetItem(f"{data['sale_revenue']:,.0f} VNĐ" if data['sale_revenue'] else "0 VNĐ")
                rent_rev_item = QTableWidgetItem(f"{data['rental_revenue']:,.0f} VNĐ" if data['rental_revenue'] else "0 VNĐ")
                total_rev_item = QTableWidgetItem(f"{data['total_revenue']:,.0f} VNĐ" if data['total_revenue'] else "0 VNĐ")
                total_rev_item.setForeground(Qt.GlobalColor.darkRed)
                
                self.ui.tableRevenue.setItem(row_index, 0, stt_item)
                self.ui.tableRevenue.setItem(row_index, 1, date_item)
                self.ui.tableRevenue.setItem(row_index, 2, bill_item)
                self.ui.tableRevenue.setItem(row_index, 3, sale_rev_item)
                self.ui.tableRevenue.setItem(row_index, 4, rent_rev_item)
                self.ui.tableRevenue.setItem(row_index, 5, total_rev_item)
        
        # Update summary cards
        if hasattr(self.ui, "lblTotalBill"):
            self.ui.lblTotalBill.setText(str(stats["total_sales_count"]))
        if hasattr(self.ui, "lblSaleRevenue"):
            self.ui.lblSaleRevenue.setText(f"{stats['total_sales_revenue']:,.0f} VNĐ")
        if hasattr(self.ui, "lblRentRevenue"):
            self.ui.lblRentRevenue.setText(f"{stats['total_rental_revenue']:,.0f} VNĐ")
        if hasattr(self.ui, "lblTotalRevenue"):
            self.ui.lblTotalRevenue.setText(f"{stats['total_revenue']:,.0f} VNĐ")

        # Update chart
        self.update_revenue_chart(stats)

    def update_revenue_chart(self, stats):
        """Update the revenue chart with sales and rental data"""
        if not hasattr(self.ui, "figure") or not hasattr(self.ui, "canvas"):
            return
        
        self.ui.figure.clear()
        ax = self.ui.figure.add_subplot(111)
        
        # Get period type for chart title
        period_type = self.ui.comboRevenueType.currentText() if hasattr(self.ui, "comboRevenueType") else "Doanh thu theo ngày"
        
        # Prepare data for chart
        dates = []
        sales_revenue = []
        rental_revenue = []
        
        # Combine sales and rental data by date
        data_by_date = {}
        
        for row in stats["sales"]:
            date = row["date"]
            if date not in data_by_date:
                data_by_date[date] = {"sales": 0, "rentals": 0}
            data_by_date[date]["sales"] = row["revenue"] or 0
        
        for row in stats["rentals"]:
            date = row["date"]
            if date not in data_by_date:
                data_by_date[date] = {"sales": 0, "rentals": 0}
            data_by_date[date]["rentals"] = row["revenue"] or 0
        
        # Sort dates and prepare chart data
        sorted_dates = sorted(data_by_date.keys())
        for date in sorted_dates:
            dates.append(date)
            sales_revenue.append(data_by_date[date]["sales"])
            rental_revenue.append(data_by_date[date]["rentals"])
        
        if dates:
            # Create bar chart
            x = range(len(dates))
            width = 0.35
            
            ax.bar([i - width/2 for i in x], sales_revenue, width, label='Doanh thu bán', color='#3498db', alpha=0.8)
            ax.bar([i + width/2 for i in x], rental_revenue, width, label='Doanh thu thuê', color='#e74c3c', alpha=0.8)
            
            # Format chart
            ax.set_xlabel('Thời gian')
            ax.set_ylabel('Doanh thu (VNĐ)')
            ax.set_title(f'Biểu đồ {period_type.lower()}', pad=12)
            ax.set_xticks(x)
            
            # Format x-axis labels based on period
            if period_type == "Doanh thu theo tháng":
                ax.set_xticklabels([d[-2:] + '/' + d[:4] for d in dates], rotation=45, ha='right')
            elif period_type == "Doanh thu theo năm":
                ax.set_xticklabels(dates, rotation=0, ha='center')
            else:
                ax.set_xticklabels(dates, rotation=45, ha='right')
            
            ax.legend()
            ax.grid(True, alpha=0.3)
            
            # Format y-axis with VND
            ax.yaxis.set_major_formatter(lambda x, p: f'{x:,.0f} VNĐ')
            
            self.ui.figure.tight_layout()
        else:
            # No data message
            ax.text(0.5, 0.5, "Chưa có dữ liệu doanh thu", ha="center", va="center", fontsize=11, color="#7f8c8d")
            ax.set_xticks([])
            ax.set_yticks([])
            ax.set_facecolor("#f7f9fc")
        
        self.ui.canvas.draw()

    def not_implemented(self):
        QMessageBox.information(self, "Thông báo", "Chức năng này chưa có trong bản hiện tại.")

    def logout(self):
        self.login_window.show()
        self.close()
