from PyQt6 import QtCore, QtGui, QtWidgets
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1400, 760)
        MainWindow.setStyleSheet("""
QMainWindow { background-color: #f5f6fa; }
QLabel { color: #2c3e50; font-size: 13px; }
QTabWidget::pane { border: 1px solid #dcdde1; background: white; border-radius: 8px; }
QTabBar::tab { background: #ecf0f1; padding: 10px 20px; margin-right: 2px;
               border-top-left-radius: 6px; border-top-right-radius: 6px;
               color: #2c3e50; font-weight: bold; }
QTabBar::tab:selected { background: #3498db; color: white; }
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox {
    border: 1px solid #bdc3c7; border-radius: 6px;
    padding: 6px; background: white; font-size: 12px; }
QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus { border: 2px solid #3498db; }
QTableWidget { background-color: white; border: 1px solid #dcdde1;
               gridline-color: #ecf0f1; font-size: 12px; }
QHeaderView::section { background-color: #3498db; color: white;
                        padding: 6px; border: none; font-weight: bold; }
QPushButton { background-color: #3498db; color: white; border-radius: 6px;
              padding: 8px 14px; font-weight: bold; }
QPushButton:hover { background-color: #2980b9; }
QPushButton:pressed { background-color: #1c5980; }
QPushButton#btnLogout { background-color: #2ecc71; }
QPushButton#btnLogout:hover { background-color: #27ae60; }
QPushButton#btnAddBook { background-color: #2980ff; color: white; }
QPushButton#btnAddBook:hover { background-color: #1f6fcc; }
QPushButton#btnUpdateBook { background-color: #f1c40f; color: #2c3e50; }
QPushButton#btnUpdateBook:hover { background-color: #d4ac0d; }
QPushButton#btnDeleteBook { background-color: #e74c3c; color: white; }
QPushButton#btnDeleteBook:hover { background-color: #c0392b; }
QPushButton#btnRefreshBook { background-color: #95a5a6; color: white; }
QPushButton#btnRefreshBook:hover { background-color: #7f8c8d; }
QPushButton#btnAddCustomer,
QPushButton#btnUpdateCustomer,
QPushButton#btnDeleteCustomer,
QPushButton#btnClearCustomer {
    background-color: #3498db;
    color: white;
    border: none;
    border-radius: 16px;
}
QPushButton#btnAddCustomer:hover,
QPushButton#btnUpdateCustomer:hover,
QPushButton#btnDeleteCustomer:hover,
QPushButton#btnClearCustomer:hover {
    background-color: #2980b9;
}
QPushButton#btnAddCustomer:pressed,
QPushButton#btnUpdateCustomer:pressed,
QPushButton#btnDeleteCustomer:pressed,
QPushButton#btnClearCustomer:pressed {
    background-color: #1c5980;
}
QPushButton#btnDeleteCustomer,
QPushButton#btnDeleteStaff,
QPushButton#btnDeleteSupplier {
    background-color: #e74c3c; }
QPushButton#btnDeleteCustomer:hover,
QPushButton#btnDeleteStaff:hover,
QPushButton#btnDeleteSupplier:hover {
    background-color: #c0392b; }
QPushButton#btnImportStock { background-color: #27ae60; }
QPushButton#btnImportStock:hover { background-color: #1e8449; }
""")
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.label = QtWidgets.QLabel(parent=self.centralwidget)
        self.label.setGeometry(QtCore.QRect(0, 10, 1400, 41))
        self.label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label.setText("Thành Nhân Viên")
        font = QtGui.QFont(); font.setBold(True); font.setPointSize(16)
        self.label.setFont(font)

        self.tabWidget = QtWidgets.QTabWidget(parent=self.centralwidget)
        self.tabWidget.setGeometry(QtCore.QRect(0, 55, 1400, 680))
        self.tabWidget.setObjectName("tabWidget")
        self.tabWidget.raise_()

        # ===== TAB 1: SÁCH =====
        self.tab = QtWidgets.QWidget(); self.tab.setObjectName("tab")

        self.bookInfoFrame = QtWidgets.QFrame(parent=self.tab)
        self.bookInfoFrame.setGeometry(QtCore.QRect(10, 10, 380, 560))
        self.bookInfoFrame.setStyleSheet("background:white; border:1px solid #dcdde1; border-radius:16px;")

        self.lblBookInfoTitle = QtWidgets.QLabel(parent=self.bookInfoFrame)
        self.lblBookInfoTitle.setGeometry(QtCore.QRect(30, 20, 280, 28))
        self.lblBookInfoTitle.setText("THÔNG TIN TRUYỆN")
        font = QtGui.QFont(); font.setBold(True); font.setPointSize(14)
        self.lblBookInfoTitle.setFont(font)

        self.lblBookCode = QtWidgets.QLabel(parent=self.bookInfoFrame)
        self.lblBookCode.setGeometry(QtCore.QRect(20, 60, 90, 22)); self.lblBookCode.setText("Mã truyện:")
        self.txtBookCode = QtWidgets.QLineEdit(parent=self.bookInfoFrame)
        self.txtBookCode.setGeometry(QtCore.QRect(120, 60, 200, 30)); self.txtBookCode.setObjectName("txtBookCode")
        self.txtBookCode.setPlaceholderText("Nhập mã truyện")

        self.lblBookName = QtWidgets.QLabel(parent=self.bookInfoFrame)
        self.lblBookName.setGeometry(QtCore.QRect(20, 100, 90, 22)); self.lblBookName.setText("Tên truyện:")
        self.txtBookName = QtWidgets.QLineEdit(parent=self.bookInfoFrame)
        self.txtBookName.setGeometry(QtCore.QRect(120, 100, 200, 30)); self.txtBookName.setObjectName("txtBookName")
        self.txtBookName.setPlaceholderText("Nhập tên truyện")

        self.lblAuthor = QtWidgets.QLabel(parent=self.bookInfoFrame)
        self.lblAuthor.setGeometry(QtCore.QRect(20, 140, 90, 22)); self.lblAuthor.setText("Tác giả:")
        self.txtAuthor = QtWidgets.QLineEdit(parent=self.bookInfoFrame)
        self.txtAuthor.setGeometry(QtCore.QRect(120, 140, 200, 30)); self.txtAuthor.setObjectName("txtAuthor")
        self.txtAuthor.setPlaceholderText("Nhập tác giả")

        self.lblCategory = QtWidgets.QLabel(parent=self.bookInfoFrame)
        self.lblCategory.setGeometry(QtCore.QRect(20, 180, 90, 22)); self.lblCategory.setText("Thể loại:")
        self.txtCategory = QtWidgets.QComboBox(parent=self.bookInfoFrame)
        self.txtCategory.setGeometry(QtCore.QRect(120, 180, 200, 30)); self.txtCategory.setObjectName("txtCategory")
        self.txtCategory.addItems(["Chọn thể loại", "Hành động", "Phiêu lưu", "Kinh dị", "Tình cảm", "Khoa học", "Thiếu nhi"])

        self.lblPublisher = QtWidgets.QLabel(parent=self.bookInfoFrame)
        self.lblPublisher.setGeometry(QtCore.QRect(20, 220, 90, 22)); self.lblPublisher.setText("Nhà xuất bản:")
        self.txtPublisher = QtWidgets.QLineEdit(parent=self.bookInfoFrame)
        self.txtPublisher.setGeometry(QtCore.QRect(120, 220, 200, 30)); self.txtPublisher.setObjectName("txtPublisher")
        self.txtPublisher.setPlaceholderText("Nhập nhà xuất bản")

        self.lblPriceSale = QtWidgets.QLabel(parent=self.bookInfoFrame)
        self.lblPriceSale.setGeometry(QtCore.QRect(20, 260, 90, 22)); self.lblPriceSale.setText("Giá bán (VNĐ):")
        self.spinPriceSale = QtWidgets.QDoubleSpinBox(parent=self.bookInfoFrame)
        self.spinPriceSale.setGeometry(QtCore.QRect(120, 260, 200, 30)); self.spinPriceSale.setObjectName("spinPriceSale")
        self.spinPriceSale.setMaximum(10000000000000.0)
        self.spinPriceSale.setSuffix(" VNĐ")

        self.lblPriceRent = QtWidgets.QLabel(parent=self.bookInfoFrame)
        self.lblPriceRent.setGeometry(QtCore.QRect(20, 300, 90, 22)); self.lblPriceRent.setText("Giá thuê/ngày:")
        self.spinPriceRent = QtWidgets.QDoubleSpinBox(parent=self.bookInfoFrame)
        self.spinPriceRent.setGeometry(QtCore.QRect(120, 300, 200, 30)); self.spinPriceRent.setObjectName("spinPriceRent")
        self.spinPriceRent.setMaximum(10000000000000.0)
        self.spinPriceRent.setSuffix(" VNĐ/ngày")

        self.lblStock = QtWidgets.QLabel(parent=self.bookInfoFrame)
        self.lblStock.setGeometry(QtCore.QRect(20, 340, 90, 22)); self.lblStock.setText("Số lượng tồn:")
        self.spinStock = QtWidgets.QSpinBox(parent=self.bookInfoFrame)
        self.spinStock.setGeometry(QtCore.QRect(120, 340, 200, 30)); self.spinStock.setMaximum(999999); self.spinStock.setObjectName("spinStock")

        self.lblYear = QtWidgets.QLabel(parent=self.bookInfoFrame)
        self.lblYear.setGeometry(QtCore.QRect(20, 380, 90, 22)); self.lblYear.setText("Năm XB:")
        self.spinYear = QtWidgets.QSpinBox(parent=self.bookInfoFrame)
        self.spinYear.setGeometry(QtCore.QRect(120, 380, 130, 30)); self.spinYear.setMinimum(1900); self.spinYear.setMaximum(2100); self.spinYear.setObjectName("spinYear")

        self.lblDescription = QtWidgets.QLabel(parent=self.bookInfoFrame)
        self.lblDescription.setGeometry(QtCore.QRect(20, 420, 90, 22)); self.lblDescription.setText("Mô tả:")
        self.txtDescription = QtWidgets.QTextEdit(parent=self.bookInfoFrame)
        self.txtDescription.setGeometry(QtCore.QRect(120, 420, 200, 70)); self.txtDescription.setObjectName("txtDescription")
        self.txtDescription.setPlaceholderText("Nhập mô tả truyện")

        self.btnAddBook = QtWidgets.QPushButton(parent=self.bookInfoFrame)
        self.btnAddBook.setGeometry(QtCore.QRect(10, 500, 85, 32)); self.btnAddBook.setObjectName("btnAddBook")
        self.btnAddBook.setText("Thêm")
        self.btnAddBook.setStyleSheet("background-color: #2980ff; color: white; border-radius: 6px;")
        self.btnUpdateBook = QtWidgets.QPushButton(parent=self.bookInfoFrame)
        self.btnUpdateBook.setGeometry(QtCore.QRect(100, 500, 95, 32)); self.btnUpdateBook.setObjectName("btnUpdateBook")
        self.btnUpdateBook.setText("Cập nhật")
        self.btnUpdateBook.setStyleSheet("background-color: #f1c40f; color: #2c3e50; border-radius: 6px;")
        self.btnDeleteBook = QtWidgets.QPushButton(parent=self.bookInfoFrame)
        self.btnDeleteBook.setGeometry(QtCore.QRect(200, 500, 85, 32)); self.btnDeleteBook.setObjectName("btnDeleteBook")
        self.btnDeleteBook.setText("Xóa")
        self.btnDeleteBook.setStyleSheet("background-color: #e74c3c; color: white; border-radius: 6px;")
        self.btnRefreshBook = QtWidgets.QPushButton(parent=self.bookInfoFrame)
        self.btnRefreshBook.setGeometry(QtCore.QRect(290, 500, 85, 32)); self.btnRefreshBook.setObjectName("btnRefreshBook")
        self.btnRefreshBook.setText("Làm mới")
        self.btnRefreshBook.setStyleSheet("background-color: #95a5a6; color: white; border-radius: 6px;")

        self.btnNewBook = QtWidgets.QPushButton(parent=self.tab)
        self.btnNewBook.setGeometry(QtCore.QRect(400, 10, 105, 36)); self.btnNewBook.setObjectName("btnNewBook")
        self.btnNewBook.setText("+ Thêm mới")
        self.btnRefreshTop = QtWidgets.QPushButton(parent=self.tab)
        self.btnRefreshTop.setGeometry(QtCore.QRect(510, 10, 105, 36)); self.btnRefreshTop.setObjectName("btnRefreshTop")
        self.btnRefreshTop.setText("Làm mới")
        self.txtSearchBook = QtWidgets.QLineEdit(parent=self.tab)
        self.txtSearchBook.setGeometry(QtCore.QRect(620, 10, 500, 36)); self.txtSearchBook.setObjectName("txtSearchBook")
        self.txtSearchBook.setPlaceholderText("Nhập mã hoặc tên truyện...")
        self.btnSearchBook = QtWidgets.QPushButton(parent=self.tab)
        self.btnSearchBook.setGeometry(QtCore.QRect(1130, 10, 100, 36)); self.btnSearchBook.setObjectName("btnSearchBook")
        self.btnSearchBook.setText("Tìm kiếm")
        self.btnFilterBook = QtWidgets.QPushButton(parent=self.tab)
        self.btnFilterBook.setGeometry(QtCore.QRect(1240, 10, 100, 36)); self.btnFilterBook.setObjectName("btnFilterBook")
        self.btnFilterBook.setText("Bộ lọc")

        self.tableBooks = QtWidgets.QTableWidget(parent=self.tab)
        self.tableBooks.setGeometry(QtCore.QRect(400, 60, 990, 510))
        self.tableBooks.setTextElideMode(QtCore.Qt.TextElideMode.ElideNone)
        self.tableBooks.setObjectName("tableBooks")
        self.tableBooks.setColumnCount(9); self.tableBooks.setRowCount(0)
        self.tableBooks.setHorizontalHeaderLabels([
            "Mã truyện",
            "Tên truyện",
            "Tác giả",
            "Thể loại",
            "Nhà xuất bản",
            "Giá bán",
            "Giá thuê/ngày",
            "Số lượng tồn",
            "Năm XB"
        ])
        self.tableBooks.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.ResizeMode.Stretch)
        self.tableBooks.setColumnWidth(0, 80)
        self.tableBooks.setColumnWidth(1, 150)
        self.tableBooks.setColumnWidth(2, 120)
        self.tableBooks.setColumnWidth(3, 110)
        self.tableBooks.setColumnWidth(4, 130)
        self.tableBooks.setColumnWidth(5, 90)
        self.tableBooks.setColumnWidth(6, 120)
        self.tableBooks.setColumnWidth(7, 90)
        self.tableBooks.setColumnWidth(8, 80)
        self.tableBooks.verticalHeader().setVisible(False)
        self.tableBooks_2 = self.tableBooks
        self.txtSearchBook_2 = self.txtSearchBook

        self.btnLogout = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnLogout.setGeometry(QtCore.QRect(840, 10, 100, 36)); self.btnLogout.setObjectName("btnLogout")
        self.btnLogout.setText("Đăng xuất")
        self.btnLogout_2 = self.btnLogout

        self.tabWidget.addTab(self.tab, "Quản Lý Truyện")

        # ===== TAB 2: KHÁCH HÀNG =====
        self.tab_2 = QtWidgets.QWidget(); self.tab_2.setObjectName("tab_2")

        self.customerInfoFrame = QtWidgets.QFrame(parent=self.tab_2)
        self.customerInfoFrame.setGeometry(QtCore.QRect(10, 10, 340, 520))
        self.customerInfoFrame.setStyleSheet("background:white; border:1px solid #dcdde1; border-radius:16px;")

        self.lblCustomerInfoTitle = QtWidgets.QLabel(parent=self.customerInfoFrame)
        self.lblCustomerInfoTitle.setGeometry(QtCore.QRect(20, 20, 300, 30))
        self.lblCustomerInfoTitle.setText("KHÁCH HÀNG")
        font = QtGui.QFont(); font.setBold(True); font.setPointSize(14)
        self.lblCustomerInfoTitle.setFont(font)
        self.lblCustomerInfoTitle.setStyleSheet("color: #2563eb;")

        field_style = "background-color: #f8fafc; border: 1px solid #d1d5db; border-radius: 10px; padding: 6px; color: #2c3e50;"

        self.lblCustomerId = QtWidgets.QLabel(parent=self.customerInfoFrame)
        self.lblCustomerId.setGeometry(QtCore.QRect(20, 70, 90, 22))
        self.lblCustomerId.setText("Mã KH:")
        self.txtCustomerId = QtWidgets.QLineEdit(parent=self.customerInfoFrame)
        self.txtCustomerId.setGeometry(QtCore.QRect(120, 70, 200, 30))
        self.txtCustomerId.setObjectName("txtCustomerId")
        self.txtCustomerId.setReadOnly(True)
        self.txtCustomerId.setPlaceholderText("Tự động")
        self.txtCustomerId.setStyleSheet(field_style)

        self.lblCustomerName = QtWidgets.QLabel(parent=self.customerInfoFrame)
        self.lblCustomerName.setGeometry(QtCore.QRect(20, 110, 90, 22))
        self.lblCustomerName.setText("Họ tên:")
        self.txtCustomerName = QtWidgets.QLineEdit(parent=self.customerInfoFrame)
        self.txtCustomerName.setGeometry(QtCore.QRect(120, 110, 200, 30))
        self.txtCustomerName.setObjectName("txtCustomerName")
        self.txtCustomerName.setPlaceholderText("Nhập tên khách hàng")
        self.txtCustomerName.setStyleSheet(field_style)

        self.lblCustomerPhone = QtWidgets.QLabel(parent=self.customerInfoFrame)
        self.lblCustomerPhone.setGeometry(QtCore.QRect(20, 150, 90, 22))
        self.lblCustomerPhone.setText("Số điện thoại:")
        self.txtCustomerPhone = QtWidgets.QLineEdit(parent=self.customerInfoFrame)
        self.txtCustomerPhone.setGeometry(QtCore.QRect(120, 150, 200, 30))
        self.txtCustomerPhone.setObjectName("txtCustomerPhone")
        self.txtCustomerPhone.setPlaceholderText("Nhập số điện thoại")
        self.txtCustomerPhone.setStyleSheet(field_style)

        self.lblCustomerAddress = QtWidgets.QLabel(parent=self.customerInfoFrame)
        self.lblCustomerAddress.setGeometry(QtCore.QRect(20, 190, 90, 22))
        self.lblCustomerAddress.setText("Địa chỉ:")
        self.txtCustomerAddress = QtWidgets.QLineEdit(parent=self.customerInfoFrame)
        self.txtCustomerAddress.setGeometry(QtCore.QRect(120, 190, 200, 30))
        self.txtCustomerAddress.setObjectName("txtCustomerAddress")
        self.txtCustomerAddress.setPlaceholderText("Nhập địa chỉ")
        self.txtCustomerAddress.setStyleSheet(field_style)

        self.lblCustomerBirthday = QtWidgets.QLabel(parent=self.customerInfoFrame)
        self.lblCustomerBirthday.setGeometry(QtCore.QRect(20, 230, 90, 22))
        self.lblCustomerBirthday.setText("Ngày sinh:")
        self.dateBirthday = QtWidgets.QDateEdit(parent=self.customerInfoFrame)
        self.dateBirthday.setGeometry(QtCore.QRect(120, 230, 200, 30))
        self.dateBirthday.setCalendarPopup(True)
        self.dateBirthday.setDisplayFormat("dd/MM/yyyy")
        self.dateBirthday.setObjectName("dateBirthday")
        self.dateBirthday.setStyleSheet(field_style)

        self.lblCustomerGender = QtWidgets.QLabel(parent=self.customerInfoFrame)
        self.lblCustomerGender.setGeometry(QtCore.QRect(20, 270, 90, 22))
        self.lblCustomerGender.setText("Giới tính:")
        self.comboGender = QtWidgets.QComboBox(parent=self.customerInfoFrame)
        self.comboGender.setGeometry(QtCore.QRect(120, 270, 200, 30))
        self.comboGender.setObjectName("comboGender")
        self.comboGender.addItems(["Chọn giới tính", "Nam", "Nữ", "Khác"])
        self.comboGender.setStyleSheet(field_style)

        self.lblCustomerEmail = QtWidgets.QLabel(parent=self.customerInfoFrame)
        self.lblCustomerEmail.setGeometry(QtCore.QRect(20, 310, 90, 22))
        self.lblCustomerEmail.setText("Email:")
        self.txtCustomerEmail = QtWidgets.QLineEdit(parent=self.customerInfoFrame)
        self.txtCustomerEmail.setGeometry(QtCore.QRect(120, 310, 200, 30))
        self.txtCustomerEmail.setObjectName("txtCustomerEmail")
        self.txtCustomerEmail.setPlaceholderText("Nhập email")
        self.txtCustomerEmail.setStyleSheet(field_style)

        self.lblCustomerNote = QtWidgets.QLabel(parent=self.customerInfoFrame)
        self.lblCustomerNote.setGeometry(QtCore.QRect(20, 350, 90, 22))
        self.lblCustomerNote.setText("Ghi chú:")
        self.txtCustomerNote = QtWidgets.QTextEdit(parent=self.customerInfoFrame)
        self.txtCustomerNote.setGeometry(QtCore.QRect(120, 350, 200, 90))
        self.txtCustomerNote.setObjectName("txtCustomerNote")
        self.txtCustomerNote.setPlaceholderText("Nhập ghi chú...")
        self.txtCustomerNote.setStyleSheet(field_style)

        self.btnAddCustomer = QtWidgets.QPushButton(parent=self.customerInfoFrame)
        self.btnAddCustomer.setGeometry(QtCore.QRect(20, 460, 70, 32))
        self.btnAddCustomer.setObjectName("btnAddCustomer")
        self.btnAddCustomer.setText("Thêm")
        self.btnAddCustomer.setStyleSheet(
            "background-color: #2563eb; color: white; border: none; border-radius: 16px; padding: 8px 12px; font-weight: bold;"
        )

        self.btnUpdateCustomer = QtWidgets.QPushButton(parent=self.customerInfoFrame)
        self.btnUpdateCustomer.setGeometry(QtCore.QRect(95, 460, 70, 32))
        self.btnUpdateCustomer.setObjectName("btnUpdateCustomer")
        self.btnUpdateCustomer.setText("Sửa")
        self.btnUpdateCustomer.setStyleSheet(
            "background-color: #10b981; color: white; border: none; border-radius: 16px; padding: 8px 12px; font-weight: bold;"
        )

        self.btnDeleteCustomer = QtWidgets.QPushButton(parent=self.customerInfoFrame)
        self.btnDeleteCustomer.setGeometry(QtCore.QRect(170, 460, 70, 32))
        self.btnDeleteCustomer.setObjectName("btnDeleteCustomer")
        self.btnDeleteCustomer.setText("Xóa")
        self.btnDeleteCustomer.setStyleSheet(
            "background-color: #ef4444; color: white; border: none; border-radius: 16px; padding: 8px 12px; font-weight: bold;"
        )

        self.btnClearCustomer = QtWidgets.QPushButton(parent=self.customerInfoFrame)
        self.btnClearCustomer.setGeometry(QtCore.QRect(245, 460, 70, 32))
        self.btnClearCustomer.setObjectName("btnClearCustomer")
        self.btnClearCustomer.setText("Làm mới")
        self.btnClearCustomer.setStyleSheet(
            "background-color: #6b7280; color: white; border: none; border-radius: 16px; padding: 8px 12px; font-weight: bold;"
        )

        self.txtSearchCustomer = QtWidgets.QLineEdit(parent=self.tab_2)
        self.txtSearchCustomer.setGeometry(QtCore.QRect(360, 10, 500, 32)); self.txtSearchCustomer.setObjectName("txtSearchCustomer")
        self.txtSearchCustomer.setPlaceholderText("Nhập tên, SĐT hoặc email...")

        self.btnSearchCustomer = QtWidgets.QPushButton(parent=self.tab_2)
        self.btnSearchCustomer.setGeometry(QtCore.QRect(870, 10, 93, 32)); self.btnSearchCustomer.setObjectName("btnSearchCustomer")
        self.btnSearchCustomer.setText("Tìm kiếm")

        self.btnViewLoad = QtWidgets.QPushButton(parent=self.tab_2)
        self.btnViewLoad.setGeometry(QtCore.QRect(990, 500, 100, 32)); self.btnViewLoad.setObjectName("btnViewLoad")
        self.btnViewLoad.setText("Làm mới")
        self.btnViewLoad.setStyleSheet("background-color: #2563eb; color: white; border: none; border-radius: 12px; font-weight: bold;")

        self.btnLoadDetail = QtWidgets.QPushButton(parent=self.tab_2)
        self.btnLoadDetail.setGeometry(QtCore.QRect(1100, 500, 110, 32)); self.btnLoadDetail.setObjectName("btnLoadDetail")
        self.btnLoadDetail.setText("Xem tất cả")
        self.btnLoadDetail.setStyleSheet("background-color: #2563eb; color: white; border: none; border-radius: 12px; font-weight: bold;")

        self.btnViewHistory = QtWidgets.QPushButton(parent=self.tab_2)
        self.btnViewHistory.setGeometry(QtCore.QRect(360, 500, 110, 32)); self.btnViewHistory.setObjectName("btnViewHistory")
        self.btnViewHistory.setText("Lịch sử")
        self.btnViewHistory.setStyleSheet("background-color: #14b8a6; color: white; border: none; border-radius: 12px; font-weight: bold;")

        self.lblCustomerCount = QtWidgets.QLabel(parent=self.tab_2)
        self.lblCustomerCount.setGeometry(QtCore.QRect(710, 500, 240, 32))
        self.lblCustomerCount.setText("Tổng số khách hàng: 0")
        self.lblCustomerCount.setStyleSheet("font-weight:bold;")

        self.tableCustomers = QtWidgets.QTableWidget(parent=self.tab_2)
        self.tableCustomers.setGeometry(QtCore.QRect(360, 50, 1030, 450))
        self.tableCustomers.setObjectName("tableCustomers")
        self.tableCustomers.setColumnCount(7); self.tableCustomers.setRowCount(0)
        headers = [
            "Mã KH",
            "Họ tên",
            "SĐT",
            "Địa chỉ",
            "Ngày sinh",
            "Giới tính",
            "Email"
        ]
        self.tableCustomers.setHorizontalHeaderLabels(headers)
        
        self.tableCustomers.setColumnWidth(0, 80)
        self.tableCustomers.setColumnWidth(1, 180)
        self.tableCustomers.setColumnWidth(2, 120)
        self.tableCustomers.setColumnWidth(3, 180)
        self.tableCustomers.setColumnWidth(4, 100)
        self.tableCustomers.setColumnWidth(5, 100)
        self.tableCustomers.setColumnWidth(6, 220)
        self.tableCustomers.verticalHeader().setVisible(False)
        self.tableCustomers.horizontalHeader().setStretchLastSection(True)
        self.tableCustomers_2 = self.tableCustomers

        self.tabWidget.addTab(self.tab_2, "Quản Lý Khách")

        # ===== TAB 3: THUÊ TRUYỆN =====
        self.tab_rental = QtWidgets.QWidget()
        self.tab_rental.setObjectName("tab_rental")

        self.rentalInfoFrame = QtWidgets.QFrame(parent=self.tab_rental)
        self.rentalInfoFrame.setGeometry(QtCore.QRect(10, 10, 320, 620))
        self.rentalInfoFrame.setStyleSheet("background:white; border:1px solid #dcdde1; border-radius:16px;")

        self.lblRentalInfoTitle = QtWidgets.QLabel(parent=self.rentalInfoFrame)
        self.lblRentalInfoTitle.setGeometry(QtCore.QRect(20, 20, 300, 28))
        self.lblRentalInfoTitle.setText("1. TẠO PHIẾU THUÊ")
        font = QtGui.QFont(); font.setBold(True); font.setPointSize(14)
        self.lblRentalInfoTitle.setFont(font)

        self.lblRentCustomer = QtWidgets.QLabel(parent=self.rentalInfoFrame)
        self.lblRentCustomer.setGeometry(QtCore.QRect(20, 60, 120, 22))
        self.lblRentCustomer.setText("Khách hàng:")

        self.comboRentCustomer = QtWidgets.QComboBox(parent=self.rentalInfoFrame)
        self.comboRentCustomer.setGeometry(QtCore.QRect(20, 84, 280, 30))
        self.comboRentCustomer.setObjectName("comboRentCustomer")

        self.lblRentPhone = QtWidgets.QLabel(parent=self.rentalInfoFrame)
        self.lblRentPhone.setGeometry(QtCore.QRect(20, 124, 120, 22))
        self.lblRentPhone.setText("SĐT:")

        self.txtRentPhone = QtWidgets.QLineEdit(parent=self.rentalInfoFrame)
        self.txtRentPhone.setGeometry(QtCore.QRect(20, 148, 280, 30))
        self.txtRentPhone.setReadOnly(True)
        self.txtRentPhone.setObjectName("txtRentPhone")
        self.txtRentPhone.setStyleSheet("background:#f8fafc;")

        self.lblRentAddress = QtWidgets.QLabel(parent=self.rentalInfoFrame)
        self.lblRentAddress.setGeometry(QtCore.QRect(20, 188, 120, 22))
        self.lblRentAddress.setText("Địa chỉ:")

        self.txtRentAddress = QtWidgets.QLineEdit(parent=self.rentalInfoFrame)
        self.txtRentAddress.setGeometry(QtCore.QRect(20, 212, 280, 30))
        self.txtRentAddress.setReadOnly(True)
        self.txtRentAddress.setObjectName("txtRentAddress")
        self.txtRentAddress.setStyleSheet("background:#f8fafc;")

        self.lblRentBook = QtWidgets.QLabel(parent=self.rentalInfoFrame)
        self.lblRentBook.setGeometry(QtCore.QRect(20, 252, 120, 22))
        self.lblRentBook.setText("Truyện:")

        self.comboRentBook = QtWidgets.QComboBox(parent=self.rentalInfoFrame)
        self.comboRentBook.setGeometry(QtCore.QRect(20, 276, 280, 30))
        self.comboRentBook.setObjectName("comboRentBook")


        self.lblRentPrice = QtWidgets.QLabel(parent=self.rentalInfoFrame)
        self.lblRentPrice.setGeometry(QtCore.QRect(20, 316, 140, 22))
        self.lblRentPrice.setText("Giá thuê/ngày:")

        self.txtRentPrice = QtWidgets.QLineEdit(parent=self.rentalInfoFrame)
        self.txtRentPrice.setGeometry(QtCore.QRect(170, 316, 130, 30))
        self.txtRentPrice.setReadOnly(True)
        self.txtRentPrice.setObjectName("txtRentPrice")
        self.txtRentPrice.setStyleSheet("background:#f8fafc;")

        self.lblRentDate = QtWidgets.QLabel(parent=self.rentalInfoFrame)
        self.lblRentDate.setGeometry(QtCore.QRect(20, 356, 120, 22))
        self.lblRentDate.setText("Ngày thuê:")

        self.dateRentDate = QtWidgets.QDateEdit(parent=self.rentalInfoFrame)
        self.dateRentDate.setGeometry(QtCore.QRect(170, 356, 130, 30))
        self.dateRentDate.setCalendarPopup(True)
        self.dateRentDate.setDisplayFormat("dd/MM/yyyy")
        self.dateRentDate.setDate(QtCore.QDate.currentDate())
        self.dateRentDate.setObjectName("dateRentDate")

        self.lblRentDays = QtWidgets.QLabel(parent=self.rentalInfoFrame)
        self.lblRentDays.setGeometry(QtCore.QRect(20, 396, 120, 22))
        self.lblRentDays.setText("Số ngày thuê:")

        self.spinRentDays = QtWidgets.QSpinBox(parent=self.rentalInfoFrame)
        self.spinRentDays.setGeometry(QtCore.QRect(20, 420, 120, 30))
        self.spinRentDays.setMinimum(1)
        self.spinRentDays.setMaximum(365)
        self.spinRentDays.setObjectName("spinRentDays")
        self.spinRentDays.setValue(7)

        self.lblRentQuantity = QtWidgets.QLabel(parent=self.rentalInfoFrame)
        self.lblRentQuantity.setGeometry(QtCore.QRect(170, 396, 120, 22))
        self.lblRentQuantity.setText("Số lượng:")

        self.spinRentQuantity = QtWidgets.QSpinBox(parent=self.rentalInfoFrame)
        self.spinRentQuantity.setGeometry(QtCore.QRect(170, 420, 120, 30))
        self.spinRentQuantity.setMinimum(1)
        self.spinRentQuantity.setMaximum(999)
        self.spinRentQuantity.setObjectName("spinRentQuantity")

        self.lblRentTotal = QtWidgets.QLabel(parent=self.rentalInfoFrame)
        self.lblRentTotal.setGeometry(QtCore.QRect(20, 460, 280, 22))
        self.lblRentTotal.setText("Tổng tiền dự kiến: 0 VNĐ")
        self.lblRentTotal.setStyleSheet("font-weight:bold; color:#2563eb;")

        self.lblRentDueDate = QtWidgets.QLabel(parent=self.rentalInfoFrame)
        self.lblRentDueDate.setGeometry(QtCore.QRect(20, 484, 280, 22))
        self.lblRentDueDate.setText("Ngày trả dự kiến: -")
        self.lblRentDueDate.setStyleSheet("font-size:12px; color:#2c3e50;")

        self.btnCreateRental = QtWidgets.QPushButton(parent=self.rentalInfoFrame)
        self.btnCreateRental.setGeometry(QtCore.QRect(20, 520, 130, 36))
        self.btnCreateRental.setObjectName("btnCreateRental")
        self.btnCreateRental.setText("Tạo phiếu thuê")
        self.btnCreateRental.setStyleSheet("background-color:#2563eb; color:white; border:none; border-radius:12px; font-weight:bold;")

        self.btnClearRentForm = QtWidgets.QPushButton(parent=self.rentalInfoFrame)
        self.btnClearRentForm.setGeometry(QtCore.QRect(170, 520, 140, 36))
        self.btnClearRentForm.setObjectName("btnClearRentForm")
        self.btnClearRentForm.setText("Làm mới")
        self.btnClearRentForm.setStyleSheet("background-color:#6b7280; color:white; border:none; border-radius:12px; font-weight:bold;")

        self.lblRentInfo = QtWidgets.QLabel(parent=self.rentalInfoFrame)
        self.lblRentInfo.setGeometry(QtCore.QRect(20, 568, 280, 32))
        self.lblRentInfo.setText("Lưu ý: Truyện sẽ được trừ tồn kho khi tạo phiếu thuê.")
        self.lblRentInfo.setWordWrap(True)
        self.lblRentInfo.setStyleSheet("color:#7f8c8d; font-size:12px;")

        self.txtSearchRentals = QtWidgets.QLineEdit(parent=self.tab_rental)
        self.txtSearchRentals.setGeometry(QtCore.QRect(340, 10, 340, 32))
        self.txtSearchRentals.setObjectName("txtSearchRentals")
        self.txtSearchRentals.setPlaceholderText("Nhập mã phiếu, khách hàng hoặc truyện...")

        self.btnSearchRentals = QtWidgets.QPushButton(parent=self.tab_rental)
        self.btnSearchRentals.setGeometry(QtCore.QRect(690, 10, 90, 32))
        self.btnSearchRentals.setObjectName("btnSearchRentals")
        self.btnSearchRentals.setText("Tìm kiếm")

        self.btnLoadRentals = QtWidgets.QPushButton(parent=self.tab_rental)
        self.btnLoadRentals.setGeometry(QtCore.QRect(790, 10, 90, 32))
        self.btnLoadRentals.setObjectName("btnLoadRentals")
        self.btnLoadRentals.setText("Làm mới")

        self.btnOpenReturnPage = QtWidgets.QPushButton(parent=self.tab_rental)
        self.btnOpenReturnPage.setGeometry(QtCore.QRect(1220, 10, 110, 32))
        self.btnOpenReturnPage.setObjectName("btnOpenReturnPage")
        self.btnOpenReturnPage.setText("Trả truyện")
        self.btnOpenReturnPage.setStyleSheet("background-color:#10b981; color:white; border:none; border-radius:12px; font-weight:bold;")

        self.tableRentalsStaff = QtWidgets.QTableWidget(parent=self.tab_rental)
        self.tableRentalsStaff.setGeometry(QtCore.QRect(340, 45, 1040, 520))
        self.tableRentalsStaff.setObjectName("tableRentalsStaff")
        self.tableRentalsStaff.setColumnCount(7)
        self.tableRentalsStaff.setRowCount(0)
        self.tableRentalsStaff.setHorizontalHeaderLabels([
            "Mã thuê", "Khách hàng", "Truyện", "Số lượng", "Ngày thuê", "Ngày trả", "Trạng thái"
        ])
        self.tableRentalsStaff.horizontalHeader().setStretchLastSection(True)
        self.tableRentalsStaff.verticalHeader().setVisible(False)
        self.tableRentalsStaff.setColumnWidth(0, 70)
        self.tableRentalsStaff.setColumnWidth(1, 100)
        self.tableRentalsStaff.setColumnWidth(2, 150)
        self.tableRentalsStaff.setColumnWidth(3, 250)
        self.tableRentalsStaff.setColumnWidth(4, 100)
        self.tableRentalsStaff.setColumnWidth(5, 140)
        self.tableRentalsStaff.setColumnWidth(6, 140)

        self.tabWidget.addTab(self.tab_rental, "Quản Lý Thuê")

        self.tab_return = QtWidgets.QWidget()
        self.tab_return.setObjectName("tab_return")

        self.lblReturnPageTitle = QtWidgets.QLabel(parent=self.tab_return)
        self.lblReturnPageTitle.setGeometry(QtCore.QRect(20, 10, 200, 30))
        self.lblReturnPageTitle.setText("TRẢ TRUYỆN")
        font = QtGui.QFont(); font.setPointSize(16); font.setBold(True)
        self.lblReturnPageTitle.setFont(font)

        self.returnFrame = QtWidgets.QFrame(parent=self.tab_return)
        self.returnFrame.setGeometry(QtCore.QRect(20, 60, 360, 280))
        self.returnFrame.setStyleSheet("background:white; border:1px solid #dcdde1; border-radius:16px;")

        self.lblReturnCode = QtWidgets.QLabel(parent=self.returnFrame)
        self.lblReturnCode.setGeometry(QtCore.QRect(15, 20, 120, 20))
        self.lblReturnCode.setText("Mã phiếu thuê:")

        self.txtReturnRentalCode = QtWidgets.QLineEdit(parent=self.returnFrame)
        self.txtReturnRentalCode.setGeometry(QtCore.QRect(15, 42, 330, 28))
        self.txtReturnRentalCode.setReadOnly(True)
        self.txtReturnRentalCode.setObjectName("txtReturnRentalCode")
        self.txtReturnRentalCode.setStyleSheet("background:#f8fafc;")

        self.lblReturnActualDate = QtWidgets.QLabel(parent=self.returnFrame)
        self.lblReturnActualDate.setGeometry(QtCore.QRect(15, 80, 140, 20))
        self.lblReturnActualDate.setText("Ngày trả thực tế:")

        self.dateReturnActual = QtWidgets.QDateEdit(parent=self.returnFrame)
        self.dateReturnActual.setGeometry(QtCore.QRect(15, 102, 150, 28))
        self.dateReturnActual.setCalendarPopup(True)
        self.dateReturnActual.setDisplayFormat("dd/MM/yyyy")
        self.dateReturnActual.setDate(QtCore.QDate.currentDate())
        self.dateReturnActual.setObjectName("dateReturnActual")

        self.lblReturnEarlyLate = QtWidgets.QLabel(parent=self.returnFrame)
        self.lblReturnEarlyLate.setGeometry(QtCore.QRect(15, 140, 330, 20))
        self.lblReturnEarlyLate.setText("Trả trước hạn: 0 ngày")
        self.lblReturnEarlyLate.setStyleSheet("color:#16a34a; font-size:12px;")
        self.lblReturnEarlyLate.setObjectName("lblReturnEarlyLate")

        self.lblReturnRentFee = QtWidgets.QLabel(parent=self.returnFrame)
        self.lblReturnRentFee.setGeometry(QtCore.QRect(15, 170, 330, 20))
        self.lblReturnRentFee.setText("Tiền thuê: 0 VNĐ")
        self.lblReturnRentFee.setStyleSheet("font-weight:bold; color:#1d4ed8; font-size:12px;")

        self.lblReturnFine = QtWidgets.QLabel(parent=self.returnFrame)
        self.lblReturnFine.setGeometry(QtCore.QRect(15, 200, 330, 20))
        self.lblReturnFine.setText("Tiền phạt: 0 VNĐ")
        self.lblReturnFine.setStyleSheet("font-weight:bold; color:#dc2626; font-size:12px;")

        self.btnReturnRental = QtWidgets.QPushButton(parent=self.returnFrame)
        self.btnReturnRental.setGeometry(QtCore.QRect(15, 235, 330, 36))
        self.btnReturnRental.setObjectName("btnReturnRental")
        self.btnReturnRental.setText("Xác nhận trả")
        self.btnReturnRental.setStyleSheet("background-color:#10b981; color:white; border:none; border-radius:12px; font-weight:bold;")

        self.lblReturnNote = QtWidgets.QLabel(parent=self.returnFrame)
        self.lblReturnNote.setGeometry(QtCore.QRect(15, 277, 330, 40))
        self.lblReturnNote.setText("Ghi chú: Trả đúng hạn được tính phạt 0 VNĐ.")
        self.lblReturnNote.setWordWrap(True)
        self.lblReturnNote.setStyleSheet("color:#7f8c8d; font-size:11px;")

        self.lblOverdueWarning = QtWidgets.QLabel(parent=self.tab_return)
        self.lblOverdueWarning.setGeometry(QtCore.QRect(20, 360, 920, 24))
        self.lblOverdueWarning.setText("3. CẢNH BÁO QUÁ HẠN")
        font = QtGui.QFont(); font.setBold(True); font.setPointSize(13)
        self.lblOverdueWarning.setFont(font)
        self.lblOverdueWarning.setStyleSheet("color:#b91c1c;")

        self.tableOverdueRentals = QtWidgets.QTableWidget(parent=self.tab_return)
        self.tableOverdueRentals.setGeometry(QtCore.QRect(20, 390, 1360, 150))
        self.tableOverdueRentals.setObjectName("tableOverdueRentals")
        self.tableOverdueRentals.setColumnCount(7)
        self.tableOverdueRentals.setRowCount(0)
        self.tableOverdueRentals.setHorizontalHeaderLabels([
            "Mã phiếu", "Khách hàng", "Truyện", "Ngày thuê", "Ngày trả dự kiến", "Quá hạn (ngày)", "Tiền phạt"
        ])
        self.tableOverdueRentals.horizontalHeader().setStretchLastSection(True)
        self.tableOverdueRentals.verticalHeader().setVisible(False)
        self.tableOverdueRentals.setColumnWidth(0, 70)
        self.tableOverdueRentals.setColumnWidth(1, 150)
        self.tableOverdueRentals.setColumnWidth(2, 180)
        self.tableOverdueRentals.setColumnWidth(3, 200)
        self.tableOverdueRentals.setColumnWidth(4, 230)
        self.tableOverdueRentals.setColumnWidth(5, 280)
        self.tableOverdueRentals.setColumnWidth(6, 330)

        self.lblOverdueTotal = QtWidgets.QLabel(parent=self.tab_return)
        self.lblOverdueTotal.setGeometry(QtCore.QRect(20, 550, 920, 24))
        self.lblOverdueTotal.setText("Tổng tiền phạt: 0 VNĐ")
        self.lblOverdueTotal.setStyleSheet("font-weight:bold; color:#b91c1c;")

        self.tabWidget.addTab(self.tab_return, "Trả Truyện")

        # ===== TAB 4: THỐNG KÊ =====
        self.tab_4 = QtWidgets.QWidget()
        self.tab_4.setObjectName("tab_4")

        # ===== KHUNG CHỌN THỐNG KÊ =====
        self.groupFilter = QtWidgets.QGroupBox(parent=self.tab_4)
        self.groupFilter.setGeometry(QtCore.QRect(10, 10, 1380, 90))
        self.groupFilter.setTitle("1. CHỌN LOẠI THỐNG KÊ")

        # Loại thống kê
        self.lblType = QtWidgets.QLabel(parent=self.groupFilter)
        self.lblType.setGeometry(QtCore.QRect(20, 35, 100, 25))
        self.lblType.setText("Loại thống kê:")

        self.comboRevenueType = QtWidgets.QComboBox(parent=self.groupFilter)
        self.comboRevenueType.setGeometry(QtCore.QRect(120, 30, 180, 30))
        self.comboRevenueType.addItems([
            "Doanh thu theo ngày",
            "Doanh thu theo tháng",
            "Doanh thu theo năm"
        ])

        # Từ ngày
        self.lblFrom = QtWidgets.QLabel(parent=self.groupFilter)
        self.lblFrom.setGeometry(QtCore.QRect(330, 35, 70, 25))
        self.lblFrom.setText("Từ ngày:")

        self.dateFrom = QtWidgets.QDateEdit(parent=self.groupFilter)
        self.dateFrom.setGeometry(QtCore.QRect(410, 30, 120, 30))
        self.dateFrom.setCalendarPopup(True)

        # Đến ngày
        self.lblTo = QtWidgets.QLabel(parent=self.groupFilter)
        self.lblTo.setGeometry(QtCore.QRect(545, 35, 70, 25))
        self.lblTo.setText("Đến ngày:")

        self.dateTo = QtWidgets.QDateEdit(parent=self.groupFilter)
        self.dateTo.setGeometry(QtCore.QRect(625, 30, 120, 30))
        self.dateTo.setCalendarPopup(True)

        # Nút thống kê
        self.btnStatistic = QtWidgets.QPushButton(parent=self.groupFilter)
        self.btnStatistic.setGeometry(QtCore.QRect(760, 28, 110, 35))
        self.btnStatistic.setText("📊 THỐNG KÊ")

        

        # ===== BẢNG KẾT QUẢ =====
        self.groupTable = QtWidgets.QGroupBox(parent=self.tab_4)
        self.groupTable.setGeometry(QtCore.QRect(10, 110, 1380, 210))
        self.groupTable.setTitle("2. KẾT QUẢ THỐNG KÊ")

        self.tableRevenue = QtWidgets.QTableWidget(parent=self.groupTable)
        self.tableRevenue.setGeometry(QtCore.QRect(10, 25, 1360, 180))
        self.tableRevenue.setObjectName("tableRevenue")

        self.tableRevenue.setColumnCount(6)

        headers = [
            "STT",
            "Ngày",
            "Số hóa đơn",
            "Doanh thu bán",
            "Doanh thu thuê",
            "Tổng doanh thu"
        ]

        self.tableRevenue.setHorizontalHeaderLabels(headers)
        self.tableRevenue.horizontalHeader().setStretchLastSection(True)

        # ===== KHUNG TỔNG KẾT =====
        self.groupSummary = QtWidgets.QGroupBox(parent=self.tab_4)
        self.groupSummary.setGeometry(QtCore.QRect(10, 330, 470, 220))
        self.groupSummary.setTitle("3. TỔNG KẾT")

        self.summaryCard1 = QtWidgets.QFrame(parent=self.groupSummary)
        self.summaryCard1.setGeometry(QtCore.QRect(15, 30, 200, 70))
        self.summaryCard1.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.summaryCard1.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.summaryCard1.setStyleSheet("background:#eef5ff; border:1px solid #d6e6ff; border-radius:8px;")

        self.iconSummary1 = QtWidgets.QLabel(parent=self.summaryCard1)
        self.iconSummary1.setGeometry(QtCore.QRect(10, 15, 40, 40))
        self.iconSummary1.setStyleSheet("background:#5b9dff; color:white; border-radius:20px; font-size:18px;")
        self.iconSummary1.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.iconSummary1.setText("📈")

        self.lblSummary1Title = QtWidgets.QLabel(parent=self.summaryCard1)
        self.lblSummary1Title.setGeometry(QtCore.QRect(60, 14, 140, 20))
        self.lblSummary1Title.setText("Tổng số hóa đơn")
        self.lblSummary1Title.setStyleSheet("color:#4a5d7c; font-size:8pt;")

        self.lblTotalBill = QtWidgets.QLabel(parent=self.summaryCard1)
        self.lblTotalBill.setGeometry(QtCore.QRect(60, 34, 140, 30))
        self.lblTotalBill.setText("118")
        self.lblTotalBill.setStyleSheet("color:#2e6cd1; font-weight:bold; font-size:10pt;")

        self.summaryCard2 = QtWidgets.QFrame(parent=self.groupSummary)
        self.summaryCard2.setGeometry(QtCore.QRect(15, 105, 200, 70))
        self.summaryCard2.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.summaryCard2.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.summaryCard2.setStyleSheet("background:#eef9f6; border:1px solid #d8f0eb; border-radius:8px;")

        self.lblSummary2Title = QtWidgets.QLabel(parent=self.summaryCard2)
        self.lblSummary2Title.setGeometry(QtCore.QRect(10, 10, 200, 20))
        self.lblSummary2Title.setText("Doanh thu bán")
        self.lblSummary2Title.setStyleSheet("color:#4a5d7c; font-size:8pt;")

        self.lblSaleRevenue = QtWidgets.QLabel(parent=self.summaryCard2)
        self.lblSaleRevenue.setGeometry(QtCore.QRect(10, 32, 200, 30))
        self.lblSaleRevenue.setText("30.930.000 VNĐ")
        self.lblSaleRevenue.setStyleSheet("color:#29a745; font-weight:bold; font-size:10pt;")

        self.summaryCard3 = QtWidgets.QFrame(parent=self.groupSummary)
        self.summaryCard3.setGeometry(QtCore.QRect(255, 30, 200, 70))
        self.summaryCard3.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.summaryCard3.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.summaryCard3.setStyleSheet("background:#fff5ed; border:1px solid #f6dbc8; border-radius:8px;")

        self.lblSummary3Title = QtWidgets.QLabel(parent=self.summaryCard3)
        self.lblSummary3Title.setGeometry(QtCore.QRect(10, 10, 200, 20))
        self.lblSummary3Title.setText("Doanh thu thuê")
        self.lblSummary3Title.setStyleSheet("color:#4a5d7c; font-size:8pt;")

        self.lblRentRevenue = QtWidgets.QLabel(parent=self.summaryCard3)
        self.lblRentRevenue.setGeometry(QtCore.QRect(10, 32, 200, 30))
        self.lblRentRevenue.setText("10.210.000 VNĐ")
        self.lblRentRevenue.setStyleSheet("color:#ff7a00; font-weight:bold; font-size:10pt;")

        self.summaryCard4 = QtWidgets.QFrame(parent=self.groupSummary)
        self.summaryCard4.setGeometry(QtCore.QRect(255, 105, 200, 70))
        self.summaryCard4.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.summaryCard4.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.summaryCard4.setStyleSheet("background:#f5f7ff; border:1px solid #dfe5ff; border-radius:8px;")

        self.lblSummary4Title = QtWidgets.QLabel(parent=self.summaryCard4)
        self.lblSummary4Title.setGeometry(QtCore.QRect(10, 10, 200, 20))
        self.lblSummary4Title.setText("Tổng Doanh Thu")
        self.lblSummary4Title.setStyleSheet("color:#4a5d7c; font-size:8pt;")

        self.lblTotalRevenue = QtWidgets.QLabel(parent=self.summaryCard4)
        self.lblTotalRevenue.setGeometry(QtCore.QRect(10, 32, 200, 30))
        self.lblTotalRevenue.setText("41.140.000 VNĐ")
        self.lblTotalRevenue.setStyleSheet("color:#d31727; font-weight:bold; font-size:10pt;")

        self.btnLoadRevenue = QtWidgets.QPushButton(parent=self.tab_4)
        self.btnLoadRevenue.setGeometry(QtCore.QRect(760, 540, 120, 28))
        self.btnLoadRevenue.setObjectName("btnLoadRevenue")
        self.btnLoadRevenue.setText("TẢI DỮ LIỆU")
        self.btnLoadRevenue.setVisible(False)

        # ===== BIỂU ĐỒ =====
        self.groupChart = QtWidgets.QGroupBox(parent=self.tab_4)
        self.groupChart.setGeometry(QtCore.QRect(505, 330, 875, 220))
        self.groupChart.setTitle("4. BIỂU ĐỒ DOANH THU")

        self.figure = Figure(figsize=(9.0, 2.5), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        self.canvas.setParent(self.groupChart)
        self.canvas.setSizePolicy(
            QtWidgets.QSizePolicy.Policy.Expanding,
            QtWidgets.QSizePolicy.Policy.Expanding
        )
        self.canvas.setMinimumHeight(170)
        self.canvas.updateGeometry()

        chart_layout = QtWidgets.QVBoxLayout()
        chart_layout.setContentsMargins(10, 16, 10, 10)
        chart_layout.setSpacing(0)
        chart_layout.addWidget(self.canvas)
        self.groupChart.setLayout(chart_layout)

        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.text(0.5, 0.5, "Chưa có dữ liệu", ha="center", va="center", fontsize=11, color="#7f8c8d")
        ax.set_xticks([])
        self.canvas.draw()
        ax.set_yticks([])
        ax.set_facecolor("#f7f9fc")
        self.figure.tight_layout()
        self.canvas.draw()

        self.tabWidget.addTab(self.tab_4, "Thống Kê")

        # ===== TAB 5: BÁN TRUYỆN =====
        self.tab_5 = QtWidgets.QWidget(); self.tab_5.setObjectName("tab_5")

        self.salesInfoFrame = QtWidgets.QFrame(parent=self.tab_5)
        self.salesInfoFrame.setGeometry(QtCore.QRect(10, 10, 320, 520))
        self.salesInfoFrame.setStyleSheet("background:white; border:1px solid #dcdde1; border-radius:16px;")

        self.lblSalesInfoTitle = QtWidgets.QLabel(parent=self.salesInfoFrame)
        self.lblSalesInfoTitle.setGeometry(QtCore.QRect(20, 20, 280, 30))
        self.lblSalesInfoTitle.setText("TẠO HÓA ĐƠN BÁN")
        font = QtGui.QFont(); font.setBold(True); font.setPointSize(14)
        self.lblSalesInfoTitle.setFont(font)
        self.lblSalesInfoTitle.setStyleSheet("color:#2563eb;")

        self.lblSaleCustomer = QtWidgets.QLabel(parent=self.salesInfoFrame)
        self.lblSaleCustomer.setGeometry(QtCore.QRect(20, 70, 90, 22)); self.lblSaleCustomer.setText("Khách hàng:")
        self.comboSaleCustomer = QtWidgets.QComboBox(parent=self.salesInfoFrame)
        self.comboSaleCustomer.setGeometry(QtCore.QRect(120, 70, 160, 30)); self.comboSaleCustomer.setObjectName("comboSaleCustomer")
        self.comboSaleCustomer.addItem("Chọn khách hàng")
        self.btnAddSaleCustomer = QtWidgets.QPushButton(parent=self.salesInfoFrame)
        self.btnAddSaleCustomer.setGeometry(QtCore.QRect(285, 70, 25, 30)); self.btnAddSaleCustomer.setText("+")
        self.btnAddSaleCustomer.setObjectName("btnAddSaleCustomer")
        self.btnAddSaleCustomer.setStyleSheet("background-color:#eef2ff; color:#2563eb; border:none; border-radius:8px;")

        self.lblSalePhone = QtWidgets.QLabel(parent=self.salesInfoFrame)
        self.lblSalePhone.setGeometry(QtCore.QRect(20, 110, 90, 22)); self.lblSalePhone.setText("Số điện thoại:")
        self.txtSalePhone = QtWidgets.QLineEdit(parent=self.salesInfoFrame)
        self.txtSalePhone.setGeometry(QtCore.QRect(120, 110, 190, 30)); self.txtSalePhone.setObjectName("txtSalePhone")

        self.lblSaleAddress = QtWidgets.QLabel(parent=self.salesInfoFrame)
        self.lblSaleAddress.setGeometry(QtCore.QRect(20, 150, 90, 22)); self.lblSaleAddress.setText("Địa chỉ:")
        self.txtSaleAddress = QtWidgets.QLineEdit(parent=self.salesInfoFrame)
        self.txtSaleAddress.setGeometry(QtCore.QRect(120, 150, 190, 30)); self.txtSaleAddress.setObjectName("txtSaleAddress")

        self.lblSaleBook = QtWidgets.QLabel(parent=self.salesInfoFrame)
        self.lblSaleBook.setGeometry(QtCore.QRect(20, 190, 90, 22)); self.lblSaleBook.setText("Truyện:")
        self.comboSaleBook = QtWidgets.QComboBox(parent=self.salesInfoFrame)
        self.comboSaleBook.setGeometry(QtCore.QRect(120, 190, 160, 30)); self.comboSaleBook.setObjectName("comboSaleBook")
        self.comboSaleBook.addItem("Chọn truyện")
        self.btnAddSaleBook = QtWidgets.QPushButton(parent=self.salesInfoFrame)
        self.btnAddSaleBook.setGeometry(QtCore.QRect(285, 190, 25, 30)); self.btnAddSaleBook.setText("+")
        self.btnAddSaleBook.setObjectName("btnAddSaleBook")
        self.btnAddSaleBook.setStyleSheet("background-color:#eef2ff; color:#2563eb; border:none; border-radius:8px;")

        self.lblSaleBookName = QtWidgets.QLabel(parent=self.salesInfoFrame)
        self.lblSaleBookName.setGeometry(QtCore.QRect(20, 230, 90, 22)); self.lblSaleBookName.setText("Tên truyện:")
        self.txtSaleBookName = QtWidgets.QLineEdit(parent=self.salesInfoFrame)
        self.txtSaleBookName.setGeometry(QtCore.QRect(120, 230, 190, 30)); self.txtSaleBookName.setObjectName("txtSaleBookName")

        self.lblSalePrice = QtWidgets.QLabel(parent=self.salesInfoFrame)
        self.lblSalePrice.setGeometry(QtCore.QRect(20, 270, 90, 22)); self.lblSalePrice.setText("Giá bán:")
        self.txtSalePrice = QtWidgets.QLineEdit(parent=self.salesInfoFrame)
        self.txtSalePrice.setGeometry(QtCore.QRect(120, 270, 100, 30)); self.txtSalePrice.setObjectName("txtSalePrice")
        self.txtSalePrice.setReadOnly(True)

        self.lblSaleStock = QtWidgets.QLabel(parent=self.salesInfoFrame)
        self.lblSaleStock.setGeometry(QtCore.QRect(230, 270, 80, 22)); self.lblSaleStock.setText("Tồn kho:")
        self.lblSaleStockValue = QtWidgets.QLabel(parent=self.salesInfoFrame)
        self.lblSaleStockValue.setGeometry(QtCore.QRect(290, 270, 40, 22)); self.lblSaleStockValue.setText("0")
        self.lblSaleStockValue.setStyleSheet("color:#16a34a; font-weight:bold;")

        self.lblSaleQuantity = QtWidgets.QLabel(parent=self.salesInfoFrame)
        self.lblSaleQuantity.setGeometry(QtCore.QRect(20, 310, 90, 22)); self.lblSaleQuantity.setText("Số lượng:")
        self.spinSaleQuantity = QtWidgets.QSpinBox(parent=self.salesInfoFrame)
        self.spinSaleQuantity.setGeometry(QtCore.QRect(120, 310, 100, 30)); self.spinSaleQuantity.setMinimum(1); self.spinSaleQuantity.setMaximum(999); self.spinSaleQuantity.setObjectName("spinSaleQuantity")

        self.lblSaleAmount = QtWidgets.QLabel(parent=self.salesInfoFrame)
        self.lblSaleAmount.setGeometry(QtCore.QRect(20, 350, 90, 22)); self.lblSaleAmount.setText("Thành tiền:")
        self.txtSaleAmount = QtWidgets.QLineEdit(parent=self.salesInfoFrame)
        self.txtSaleAmount.setGeometry(QtCore.QRect(120, 350, 190, 30)); self.txtSaleAmount.setObjectName("txtSaleAmount")
        self.txtSaleAmount.setReadOnly(True)

        self.lblSaleNote = QtWidgets.QLabel(parent=self.salesInfoFrame)
        self.lblSaleNote.setGeometry(QtCore.QRect(20, 390, 90, 22)); self.lblSaleNote.setText("Ghi chú:")
        self.txtSaleNote = QtWidgets.QTextEdit(parent=self.salesInfoFrame)
        self.txtSaleNote.setGeometry(QtCore.QRect(120, 390, 190, 80)); self.txtSaleNote.setObjectName("txtSaleNote")

        self.btnCreateInvoice = QtWidgets.QPushButton(parent=self.salesInfoFrame)
        self.btnCreateInvoice.setGeometry(QtCore.QRect(20, 485, 180, 35)); self.btnCreateInvoice.setText("Tạo hóa đơn")
        self.btnCreateInvoice.setObjectName("btnCreateInvoice")
        self.btnCreateInvoice.setStyleSheet("background-color:#10b981; color:white; border:none; border-radius:12px; font-weight:bold;")

        self.btnResetSale = QtWidgets.QPushButton(parent=self.salesInfoFrame)
        self.btnResetSale.setGeometry(QtCore.QRect(220, 485, 100, 35)); self.btnResetSale.setText("Làm mới")
        self.btnResetSale.setObjectName("btnResetSale")
        self.btnResetSale.setStyleSheet("background-color:#2563eb; color:white; border:none; border-radius:12px; font-weight:bold;")

        self.invoiceListFrame = QtWidgets.QFrame(parent=self.tab_5)
        self.invoiceListFrame.setGeometry(QtCore.QRect(340, 10, 1040, 520))
        self.invoiceListFrame.setStyleSheet("background:white; border:1px solid #dcdde1; border-radius:16px;")

        self.lblInvoiceListTitle = QtWidgets.QLabel(parent=self.invoiceListFrame)
        self.lblInvoiceListTitle.setGeometry(QtCore.QRect(20, 20, 380, 30)); self.lblInvoiceListTitle.setText("DANH SÁCH HÓA ĐƠN BÁN")
        self.lblInvoiceListTitle.setFont(font)
        self.lblInvoiceListTitle.setStyleSheet("color:#2563eb;")

        self.lblInvoiceFrom = QtWidgets.QLabel(parent=self.invoiceListFrame)
        self.lblInvoiceFrom.setGeometry(QtCore.QRect(20, 70, 60, 22)); self.lblInvoiceFrom.setText("Từ ngày:")
        self.dateSaleFrom = QtWidgets.QDateEdit(parent=self.invoiceListFrame)
        self.dateSaleFrom.setGeometry(QtCore.QRect(20, 95, 140, 30)); self.dateSaleFrom.setCalendarPopup(True); self.dateSaleFrom.setObjectName("dateSaleFrom")
        self.dateSaleFrom.setDate(QtCore.QDate.currentDate().addDays(-30))
        self.lblInvoiceTo = QtWidgets.QLabel(parent=self.invoiceListFrame)
        self.lblInvoiceTo.setGeometry(QtCore.QRect(180, 70, 70, 22)); self.lblInvoiceTo.setText("Đến ngày:")
        self.dateSaleTo = QtWidgets.QDateEdit(parent=self.invoiceListFrame)
        self.dateSaleTo.setGeometry(QtCore.QRect(180, 95, 140, 30)); self.dateSaleTo.setCalendarPopup(True); self.dateSaleTo.setObjectName("dateSaleTo")
        self.dateSaleTo.setDate(QtCore.QDate.currentDate())

        self.lblInvoiceCustomer = QtWidgets.QLabel(parent=self.invoiceListFrame)
        self.lblInvoiceCustomer.setGeometry(QtCore.QRect(20, 140, 90, 22)); self.lblInvoiceCustomer.setText("Khách hàng:")
        self.comboInvoiceCustomer = QtWidgets.QComboBox(parent=self.invoiceListFrame)
        self.comboInvoiceCustomer.setGeometry(QtCore.QRect(20, 165, 560, 30)); self.comboInvoiceCustomer.setObjectName("comboInvoiceCustomer")
        self.comboInvoiceCustomer.addItem("Tất cả")

        self.btnSearchInvoice = QtWidgets.QPushButton(parent=self.invoiceListFrame)
        self.btnSearchInvoice.setGeometry(QtCore.QRect(20, 210, 170, 36)); self.btnSearchInvoice.setText("Tìm kiếm")
        self.btnSearchInvoice.setObjectName("btnSearchInvoice")
        self.btnSearchInvoice.setStyleSheet("background-color:#2563eb; color:white; border:none; border-radius:12px; font-weight:bold;")

        self.btnPrintInvoice = QtWidgets.QPushButton(parent=self.invoiceListFrame)
        self.btnPrintInvoice.setGeometry(QtCore.QRect(210, 210, 170, 36)); self.btnPrintInvoice.setText("Xuất Excel")
        self.btnPrintInvoice.setObjectName("btnPrintInvoice")
        self.btnPrintInvoice.setStyleSheet("background-color:#10b981; color:white; border:none; border-radius:12px; font-weight:bold;")

        self.btnViewInvoiceDetails = QtWidgets.QPushButton(parent=self.invoiceListFrame)
        self.btnViewInvoiceDetails.setGeometry(QtCore.QRect(400, 210, 170, 36)); self.btnViewInvoiceDetails.setText("Xem chi tiết hóa đơn")
        self.btnViewInvoiceDetails.setObjectName("btnViewInvoiceDetails")
        self.btnViewInvoiceDetails.setStyleSheet("background-color:#2563eb; color:white; border:none; border-radius:12px; font-weight:bold;")

        self.tableSaleInvoices = QtWidgets.QTableWidget(parent=self.invoiceListFrame)
        self.tableSaleInvoices.setGeometry(QtCore.QRect(20, 260, 1000, 230)); self.tableSaleInvoices.setObjectName("tableSaleInvoices")
        self.tableSaleInvoices.setColumnCount(4); self.tableSaleInvoices.setRowCount(0)
        for i, t in enumerate(["Mã HD","Ngày bán","Khách hàng","Tổng tiền"]):
            it = QtWidgets.QTableWidgetItem(); it.setText(t)
            self.tableSaleInvoices.setHorizontalHeaderItem(i, it)
        self.tableSaleInvoices.horizontalHeader().setStretchLastSection(True)

        self.lblInvoiceCount = QtWidgets.QLabel(parent=self.invoiceListFrame)
        self.lblInvoiceCount.setGeometry(QtCore.QRect(20, 500, 220, 20)); self.lblInvoiceCount.setText("Tổng số hóa đơn: 0")
        self.lblInvoiceCount.setStyleSheet("font-weight:bold;")

        self.tabWidget.addTab(self.tab_5, "Bán Truyện")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 960, 26))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 960, 26))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        self.tabWidget.setCurrentIndex(0)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle("Thành Nhân Viên")
        self.label.setText("THÀNH NHÂN VIÊN")
        self.btnAddBook.setText("THÊM")
        self.btnUpdateBook.setText("CẬP NHẬT")
        self.btnDeleteBook.setText("XÓA")
        self.btnSearchBook.setText("TÌM KIẾM")
        self.btnLogout.setText("ĐĂNG XUẤT")
        if hasattr(self, "btnLoadDetail"):
            self.btnLoadDetail.setText("XEM TẤT CẢ")
        if hasattr(self, "btnViewHistory"):
            self.btnViewHistory.setText("LỊCH SỬ")
        if hasattr(self, "btnAddCustomer"):
            self.btnAddCustomer.setText("Thêm")
        self.btnUpdateCustomer.setText("Sửa")
        self.btnDeleteCustomer.setText("Xóa")
        if hasattr(self, "btnClearCustomer"):
            self.btnClearCustomer.setText("Làm mới")
        self.btnSearchCustomer.setText("TÌM KIẾM")
        self.btnViewLoad.setText("LÀM MỚI")
        if hasattr(self, "btnSearchStaff"):
            self.btnSearchStaff.setText("TÌM KIẾM")
        if hasattr(self, "btnAddStaff"):
            self.btnAddStaff.setText("THÊM NHÂN VIÊN")
        if hasattr(self, "btnEditStaff"):
            self.btnEditStaff.setText("SỬA")
        if hasattr(self, "btnLockStaff"):
            self.btnLockStaff.setText("KHÓA")
        if hasattr(self, "btnDeleteStaff"):
            self.btnDeleteStaff.setText("XÓA")
        if hasattr(self, "btnRefreshStaff"):
            self.btnRefreshStaff.setText("LÀM MỚI")
        self.btnLoadRevenue.setText("TẢI DỮ LIỆU")
        if hasattr(self, "btnAddPromo"):
            self.btnAddPromo.setText("Thêm")
        if hasattr(self, "btnDeletePromo"):
            self.btnDeletePromo.setText("Xóa")
