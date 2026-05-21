from PyQt6 import QtCore, QtGui, QtWidgets
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1200, 700)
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
QPushButton#btnDeleteBook, QPushButton#btnDeleteCustomer,
QPushButton#btnDeleteStaff, QPushButton#btnDeleteSupplier {
    background-color: #e74c3c; }
QPushButton#btnDeleteBook:hover, QPushButton#btnDeleteCustomer:hover,
QPushButton#btnDeleteStaff:hover, QPushButton#btnDeleteSupplier:hover {
    background-color: #c0392b; }
QPushButton#btnImportStock { background-color: #27ae60; }
QPushButton#btnImportStock:hover { background-color: #1e8449; }
""")
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.label = QtWidgets.QLabel(parent=self.centralwidget)
        self.label.setGeometry(QtCore.QRect(0, 10, 1200, 41))
        self.label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label.setText("QUẢN LÝ HỆ THỐNG")
        font = QtGui.QFont(); font.setBold(True); font.setPointSize(16)
        self.label.setFont(font)

        self.tabWidget = QtWidgets.QTabWidget(parent=self.centralwidget)
        self.tabWidget.setGeometry(QtCore.QRect(0, 55, 1200, 620))
        self.tabWidget.setObjectName("tabWidget")
        self.tabWidget.raise_()

        # ===== TAB 1: SÁCH =====
        self.tab = QtWidgets.QWidget(); self.tab.setObjectName("tab")
        self.txtSearchBook = QtWidgets.QLineEdit(parent=self.tab)
        self.txtSearchBook.setGeometry(QtCore.QRect(670, 1, 241, 31))
        self.txtSearchBook.setObjectName("txtSearchBook")
        self.tableBooks = QtWidgets.QTableWidget(parent=self.tab)
        self.tableBooks.setGeometry(QtCore.QRect(0, 40, 1200, 330))
        self.tableBooks.setTextElideMode(QtCore.Qt.TextElideMode.ElideNone)
        self.tableBooks.setObjectName("tableBooks")
        self.tableBooks.setColumnCount(0); self.tableBooks.setRowCount(0)
        self.tableBooks.horizontalHeader().setStretchLastSection(True)
        self.txtBookName = QtWidgets.QLineEdit(parent=self.tab)
        self.txtBookName.setGeometry(QtCore.QRect(10, 1, 111, 31)); self.txtBookName.setObjectName("txtBookName")
        self.txtAuthor = QtWidgets.QLineEdit(parent=self.tab)
        self.txtAuthor.setGeometry(QtCore.QRect(130, 1, 130, 31)); self.txtAuthor.setObjectName("txtAuthor")
        self.txtCategory = QtWidgets.QComboBox(parent=self.tab)
        self.txtCategory.setGeometry(QtCore.QRect(270, 1, 120, 31)); self.txtCategory.setObjectName("txtCategory")
        self.txtPublisher = QtWidgets.QLineEdit(parent=self.tab)
        self.txtPublisher.setGeometry(QtCore.QRect(400, 1, 130, 31)); self.txtPublisher.setObjectName("txtPublisher")
        self.spinPriceSale = QtWidgets.QDoubleSpinBox(parent=self.tab)
        self.spinPriceSale.setGeometry(QtCore.QRect(10, 382, 140, 31))
        self.spinPriceSale.setMaximum(10000000000000.0); self.spinPriceSale.setObjectName("spinPriceSale")
        self.spinPriceRent = QtWidgets.QDoubleSpinBox(parent=self.tab)
        self.spinPriceRent.setGeometry(QtCore.QRect(160, 382, 140, 31))
        self.spinPriceRent.setMaximum(10000000000000.0); self.spinPriceRent.setObjectName("spinPriceRent")
        self.spinStock = QtWidgets.QSpinBox(parent=self.tab)
        self.spinStock.setGeometry(QtCore.QRect(310, 382, 120, 31))
        self.spinStock.setMaximum(999999); self.spinStock.setObjectName("spinStock")
        # Combobox chọn NCC
        lbl_ncc = QtWidgets.QLabel(parent=self.tab)
        lbl_ncc.setGeometry(QtCore.QRect(445, 385, 70, 22)); lbl_ncc.setText("NCC:")
        lbl_ncc.setStyleSheet("font-size:12px; color:#2c3e50;")
        self.comboBookSupplier = QtWidgets.QComboBox(parent=self.tab)
        self.comboBookSupplier.setGeometry(QtCore.QRect(480, 382, 200, 31))
        self.comboBookSupplier.setObjectName("comboBookSupplier")
        self.btnAddBook = QtWidgets.QPushButton(parent=self.tab)
        self.btnAddBook.setGeometry(QtCore.QRect(10, 425, 100, 28)); self.btnAddBook.setObjectName("btnAddBook")
        self.btnUpdateBook = QtWidgets.QPushButton(parent=self.tab)
        self.btnUpdateBook.setGeometry(QtCore.QRect(115, 425, 100, 28)); self.btnUpdateBook.setObjectName("btnUpdateBook")
        self.btnDeleteBook = QtWidgets.QPushButton(parent=self.tab)
        self.btnDeleteBook.setGeometry(QtCore.QRect(220, 425, 100, 28)); self.btnDeleteBook.setObjectName("btnDeleteBook")
        self.btnSearchBook = QtWidgets.QPushButton(parent=self.tab)
        self.btnSearchBook.setGeometry(QtCore.QRect(490, 425, 100, 28)); self.btnSearchBook.setObjectName("btnSearchBook")
        self.btnLogout = QtWidgets.QPushButton(parent=self.tab)
        self.btnLogout.setGeometry(QtCore.QRect(700, 382, 100, 28)); self.btnLogout.setObjectName("btnLogout")
        self.btnLoadDetail = QtWidgets.QPushButton(parent=self.tab)
        self.btnLoadDetail.setGeometry(QtCore.QRect(805, 425, 100, 28)); self.btnLoadDetail.setObjectName("btnLoadDetail")
        self.tabWidget.addTab(self.tab, "Quản Lý Truyện")

        # ===== TAB 2: KHÁCH HÀNG =====
        self.tab_2 = QtWidgets.QWidget(); self.tab_2.setObjectName("tab_2")
        self.tableCustomers = QtWidgets.QTableWidget(parent=self.tab_2)
        self.tableCustomers.setGeometry(QtCore.QRect(0, 40, 1200, 380))
        self.tableCustomers.setObjectName("tableCustomers")
        self.tableCustomers.setColumnCount(4); self.tableCustomers.setRowCount(0)
        for i, t in enumerate(["HỌ TÊN","SĐT","EMAIL","ĐỊA CHỈ"]):
            it = QtWidgets.QTableWidgetItem(); it.setText(t)
            self.tableCustomers.setHorizontalHeaderItem(i, it)
        self.txtSearchCustomer = QtWidgets.QLineEdit(parent=self.tab_2)
        self.txtSearchCustomer.setGeometry(QtCore.QRect(642, 10, 251, 28)); self.txtSearchCustomer.setObjectName("txtSearchCustomer")
        self.btnViewHistory = QtWidgets.QPushButton(parent=self.tab_2)
        self.btnViewHistory.setGeometry(QtCore.QRect(60, 435, 100, 28)); self.btnViewHistory.setObjectName("btnViewHistory")
        self.btnDeleteCustomer = QtWidgets.QPushButton(parent=self.tab_2)
        self.btnDeleteCustomer.setGeometry(QtCore.QRect(240, 435, 130, 28)); self.btnDeleteCustomer.setObjectName("btnDeleteCustomer")
        self.btnUpdateCustomer = QtWidgets.QPushButton(parent=self.tab_2)
        self.btnUpdateCustomer.setGeometry(QtCore.QRect(475, 435, 100, 28)); self.btnUpdateCustomer.setObjectName("btnUpdateCustomer")
        self.btnSearchCustomer = QtWidgets.QPushButton(parent=self.tab_2)
        self.btnSearchCustomer.setGeometry(QtCore.QRect(780, 435, 100, 28)); self.btnSearchCustomer.setObjectName("btnSearchCustomer")
        self.btnViewLoad = QtWidgets.QPushButton(parent=self.tab_2)
        self.btnViewLoad.setGeometry(QtCore.QRect(620, 435, 100, 28)); self.btnViewLoad.setObjectName("btnViewLoad")
        self.tabWidget.addTab(self.tab_2, "Quản Lý Khách")

        # ===== TAB 3: NHÂN VIÊN =====
        self.tab_3 = QtWidgets.QWidget()
        self.tab_3.setObjectName("tab_3")

        # ===== TITLE =====
        self.lblStaffTitle = QtWidgets.QLabel(parent=self.tab_3)
        self.lblStaffTitle.setGeometry(QtCore.QRect(20, 10, 420, 40))
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.lblStaffTitle.setFont(font)
      

        self.lblStaffSub = QtWidgets.QLabel(parent=self.tab_3)
        self.lblStaffSub.setGeometry(QtCore.QRect(20, 45, 350, 20))
        
        self.lblStaffSub.setStyleSheet("color:#7f8c8d;")

        # ===== SEARCH =====

        self.txtSearchStaff = QtWidgets.QLineEdit(parent=self.tab_3)
        self.txtSearchStaff.setGeometry(QtCore.QRect(20, 55, 320, 32))
        self.txtSearchStaff.setPlaceholderText("Tìm kiếm nhân viên...")

        self.comboRole = QtWidgets.QComboBox(parent=self.tab_3)
        self.comboRole.setGeometry(QtCore.QRect(350, 55, 200, 32))
        self.comboRole.addItems([
            "Tất cả chức vụ",
            "Nhân viên"
        ])

        self.comboStatus = QtWidgets.QComboBox(parent=self.tab_3)
        self.comboStatus.setGeometry(QtCore.QRect(560, 55, 220, 32))
        self.comboStatus.addItems([
            "Tất cả trạng thái",
            "Hoạt động",
            "Tạm khóa",
            "Nghỉ việc"
        ])

        self.btnSearchStaff = QtWidgets.QPushButton(parent=self.tab_3)
        self.btnSearchStaff.setGeometry(QtCore.QRect(910, 55, 160, 32))
        self.btnSearchStaff.setText("TÌM KIẾM")

        # ===== TABLE =====

        self.tableStaff = QtWidgets.QTableWidget(parent=self.tab_3)
        self.tableStaff.setGeometry(QtCore.QRect(20, 100, 760, 350))
        self.tableStaff.setObjectName("tableStaff")

        self.tableStaff.setColumnCount(8)

        headers = [
            "Họ tên",
            "Tên đăng nhập",
            "Email",
            "SĐT",
            "Chức vụ",
            "Lương",
            "Mật khẩu",
            "Trạng thái"
        ]

        self.tableStaff.setHorizontalHeaderLabels(headers)
        self.tableStaff.horizontalHeader().setStretchLastSection(True)
        self.tableStaff.setColumnWidth(0, 140)
        self.tableStaff.setColumnWidth(1, 180)
        self.tableStaff.setColumnWidth(2, 100)
        self.tableStaff.setColumnWidth(3, 100)
        self.tableStaff.setColumnWidth(4, 100)
        self.tableStaff.setColumnWidth(5, 120)
        self.tableStaff.setRowCount(0)

        # ===== KHUNG THÔNG TIN =====

        self.staffInfo = QtWidgets.QFrame(parent=self.tab_3)
        self.staffInfo.setGeometry(QtCore.QRect(800, 100, 320, 420))
        self.staffInfo.setStyleSheet("""
            background:white;
            border:1px solid #dcdde1;
            border-radius:12px;
        """)

        self.lblInfoTitle = QtWidgets.QLabel(parent=self.staffInfo)
        self.lblInfoTitle.setGeometry(QtCore.QRect(60, 10, 200, 25))
        self.lblInfoTitle.setText("THÔNG TIN CHI TIẾT")
        self.lblInfoTitle.setStyleSheet("""
            font-size:14px;
            font-weight:bold;
        """)

        self.lblAvatar = QtWidgets.QLabel(parent=self.staffInfo)
        self.lblAvatar.setGeometry(QtCore.QRect(110, 45, 100, 100))
        self.lblAvatar.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.lblAvatar.setStyleSheet("""
            background:#ecf0f1;
            border-radius:50px;
            font-size:45px;
        """)
        self.lblAvatar.setText("👨")

        self.btnChangeAvatar = QtWidgets.QPushButton(parent=self.staffInfo)
        self.btnChangeAvatar.setGeometry(QtCore.QRect(110, 150, 100, 25))
        self.btnChangeAvatar.setText("Đổi ảnh")
        self.btnChangeAvatar.setStyleSheet("""
            border:none;
            background:#3498db;
            color:white;
            border-radius:12px;
        """)

        self.lblStaffName = QtWidgets.QLabel(parent=self.staffInfo)
        self.lblStaffName.setGeometry(QtCore.QRect(60, 180, 200, 25))
        self.lblStaffName.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.lblStaffName.setText("Nguyễn Văn A")
        self.lblStaffName.setStyleSheet("""
            font-size:16px;
            font-weight:bold;
        """)

        self.lblStaffRole = QtWidgets.QLabel(parent=self.staffInfo)
        self.lblStaffRole.setGeometry(QtCore.QRect(60, 205, 200, 20))
        self.lblStaffRole.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.lblStaffRole.setText("Quản trị viên")
        self.lblStaffRole.setStyleSheet("""
            color:#27ae60;
        """)

        self.lblInfo = QtWidgets.QLabel(parent=self.staffInfo)
        self.lblInfo.setGeometry(QtCore.QRect(20, 235, 280, 165))
        self.lblInfo.setWordWrap(True)
        self.lblInfo.setAlignment(QtCore.Qt.AlignmentFlag.AlignHCenter | QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.lblInfo.setText("""Username: admin

Email: admin@gmail.com

SĐT: 0999999999

Ngày sinh: 15/05/1990
""")

        # ===== BUTTON =====

        self.btnAddStaff = QtWidgets.QPushButton(parent=self.tab_3)
        self.btnAddStaff.setGeometry(QtCore.QRect(30, 470, 140, 36))
        self.btnAddStaff.setText("THÊM NHÂN VIÊN")
        self.btnAddStaff.setStyleSheet("""
            background:#3498db;
            color:white;
            border-radius:8px;
            font-weight:bold;
        """)

        self.btnEditStaff = QtWidgets.QPushButton(parent=self.tab_3)
        self.btnEditStaff.setGeometry(QtCore.QRect(185, 470, 100, 36))
        self.btnEditStaff.setText("SỬA")
        self.btnEditStaff.setStyleSheet("""
            background:#2ecc71;
            color:white;
            border-radius:8px;
            font-weight:bold;
        """)

        self.btnLockStaff = QtWidgets.QPushButton(parent=self.tab_3)
        self.btnLockStaff.setGeometry(QtCore.QRect(300, 470, 100, 36))
        self.btnLockStaff.setText("KHÓA")
        self.btnLockStaff.setStyleSheet("""
            background:#f39c12;
            color:white;
            border-radius:8px;
            font-weight:bold;
        """)

        self.btnDeleteStaff = QtWidgets.QPushButton(parent=self.tab_3)
        self.btnDeleteStaff.setGeometry(QtCore.QRect(415, 470, 100, 36))
        self.btnDeleteStaff.setText("XÓA")
        self.btnDeleteStaff.setStyleSheet("""
            background:#e74c3c;
            color:white;
            border-radius:8px;
            font-weight:bold;
        """)

        self.btnRefreshStaff = QtWidgets.QPushButton(parent=self.tab_3)
        self.btnRefreshStaff.setGeometry(QtCore.QRect(530, 470, 100, 36))
        self.btnRefreshStaff.setText("LÀM MỚI")
        self.btnRefreshStaff.setStyleSheet("""
            background:#7f8c8d;
            color:white;
            border-radius:8px;
            font-weight:bold;
        """)

        self.tabWidget.addTab(self.tab_3, "Quản Lý Nhân Viên")

        # ===== TAB 4: THỐNG KÊ =====
        self.tab_4 = QtWidgets.QWidget()
        self.tab_4.setObjectName("tab_4")

        # ===== KHUNG CHỌN THỐNG KÊ =====
        self.groupFilter = QtWidgets.QGroupBox(parent=self.tab_4)
        self.groupFilter.setGeometry(QtCore.QRect(20, 20, 1160, 100))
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
        self.groupTable.setGeometry(QtCore.QRect(20, 140, 1160, 170))
        self.groupTable.setTitle("2. KẾT QUẢ THỐNG KÊ")

        self.tableRevenue = QtWidgets.QTableWidget(parent=self.groupTable)
        self.tableRevenue.setGeometry(QtCore.QRect(10, 25, 1140, 140))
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
        self.groupSummary.setGeometry(QtCore.QRect(20, 330, 540, 240))
        self.groupSummary.setTitle("3. TỔNG KẾT")

        self.summaryCard1 = QtWidgets.QFrame(parent=self.groupSummary)
        self.summaryCard1.setGeometry(QtCore.QRect(20, 30, 240, 80))
        self.summaryCard1.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.summaryCard1.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.summaryCard1.setStyleSheet("background:#eef5ff; border:1px solid #d6e6ff; border-radius:8px;")

        self.iconSummary1 = QtWidgets.QLabel(parent=self.summaryCard1)
        self.iconSummary1.setGeometry(QtCore.QRect(10, 20, 40, 40))
        self.iconSummary1.setStyleSheet("background:#5b9dff; color:white; border-radius:20px; font-size:18px;")
        self.iconSummary1.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.iconSummary1.setText("📈")

        self.lblSummary1Title = QtWidgets.QLabel(parent=self.summaryCard1)
        self.lblSummary1Title.setGeometry(QtCore.QRect(60, 18, 180, 20))
        self.lblSummary1Title.setText("Tổng số hóa đơn")
        self.lblSummary1Title.setStyleSheet("color:#4a5d7c; font-size:7pt;")

        self.lblTotalBill = QtWidgets.QLabel(parent=self.summaryCard1)
        self.lblTotalBill.setGeometry(QtCore.QRect(60, 38, 180, 30))
        self.lblTotalBill.setText("118")
        self.lblTotalBill.setStyleSheet("color:#2e6cd1; font-weight:bold; font-size:9pt;")

        self.summaryCard2 = QtWidgets.QFrame(parent=self.groupSummary)
        self.summaryCard2.setGeometry(QtCore.QRect(20, 125, 240, 80))
        self.summaryCard2.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.summaryCard2.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.summaryCard2.setStyleSheet("background:#eef9f6; border:1px solid #d8f0eb; border-radius:8px;")

        self.lblSummary2Title = QtWidgets.QLabel(parent=self.summaryCard2)
        self.lblSummary2Title.setGeometry(QtCore.QRect(10, 15, 200, 20))
        self.lblSummary2Title.setText("Doanh thu bán")
        self.lblSummary2Title.setStyleSheet("color:#4a5d7c; font-size:7pt;")

        self.lblSaleRevenue = QtWidgets.QLabel(parent=self.summaryCard2)
        self.lblSaleRevenue.setGeometry(QtCore.QRect(10, 35, 220, 30))
        self.lblSaleRevenue.setText("30.930.000 VNĐ")
        self.lblSaleRevenue.setStyleSheet("color:#29a745; font-weight:bold; font-size:9pt;")

        self.summaryCard3 = QtWidgets.QFrame(parent=self.groupSummary)
        self.summaryCard3.setGeometry(QtCore.QRect(280, 30, 240, 80))
        self.summaryCard3.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.summaryCard3.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.summaryCard3.setStyleSheet("background:#fff5ed; border:1px solid #f6dbc8; border-radius:8px;")

        self.lblSummary3Title = QtWidgets.QLabel(parent=self.summaryCard3)
        self.lblSummary3Title.setGeometry(QtCore.QRect(10, 15, 200, 20))
        self.lblSummary3Title.setText("Doanh thu thuê")
        self.lblSummary3Title.setStyleSheet("color:#4a5d7c; font-size:7pt;")

        self.lblRentRevenue = QtWidgets.QLabel(parent=self.summaryCard3)
        self.lblRentRevenue.setGeometry(QtCore.QRect(10, 35, 220, 30))
        self.lblRentRevenue.setText("10.210.000 VNĐ")
        self.lblRentRevenue.setStyleSheet("color:#ff7a00; font-weight:bold; font-size:9pt;")

        self.summaryCard4 = QtWidgets.QFrame(parent=self.groupSummary)
        self.summaryCard4.setGeometry(QtCore.QRect(280, 125, 240, 80))
        self.summaryCard4.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.summaryCard4.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.summaryCard4.setStyleSheet("background:#f5f7ff; border:1px solid #dfe5ff; border-radius:8px;")

        self.lblSummary4Title = QtWidgets.QLabel(parent=self.summaryCard4)
        self.lblSummary4Title.setGeometry(QtCore.QRect(10, 15, 200, 20))
        self.lblSummary4Title.setText("Tổng Doanh Thu")
        self.lblSummary4Title.setStyleSheet("color:#4a5d7c; font-size:7pt;")

        self.lblTotalRevenue = QtWidgets.QLabel(parent=self.summaryCard4)
        self.lblTotalRevenue.setGeometry(QtCore.QRect(10, 35, 220, 30))
        self.lblTotalRevenue.setText("41.140.000 VNĐ")
        self.lblTotalRevenue.setStyleSheet("color:#d31727; font-weight:bold; font-size:9pt;")

        self.btnLoadRevenue = QtWidgets.QPushButton(parent=self.tab_4)
        self.btnLoadRevenue.setGeometry(QtCore.QRect(760, 540, 120, 28))
        self.btnLoadRevenue.setObjectName("btnLoadRevenue")
        self.btnLoadRevenue.setText("TẢI DỮ LIỆU")
        self.btnLoadRevenue.setVisible(False)

        # ===== BIỂU ĐỒ =====
        self.groupChart = QtWidgets.QGroupBox(parent=self.tab_4)
        self.groupChart.setGeometry(QtCore.QRect(560, 330, 620, 240))
        self.groupChart.setTitle("4. BIỂU ĐỒ DOANH THU")

        self.figure = Figure(figsize=(8.5, 3.2), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        self.canvas.setParent(self.groupChart)
        self.canvas.setSizePolicy(
            QtWidgets.QSizePolicy.Policy.Expanding,
            QtWidgets.QSizePolicy.Policy.Expanding
        )
        self.canvas.setMinimumHeight(180)
        self.canvas.updateGeometry()

        chart_layout = QtWidgets.QVBoxLayout()
        chart_layout.setContentsMargins(20, 20, 20, 20)
        chart_layout.setSpacing(4)
        chart_layout.addWidget(self.canvas)
        self.groupChart.setLayout(chart_layout)

        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.text(0.5, 0.5, "Chưa có dữ liệu", ha="center", va="center", fontsize=11, color="#7f8c8d")
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_facecolor("#f7f9fc")
        self.figure.subplots_adjust(left=0.12, right=0.98, top=0.90, bottom=0.12)
        self.canvas.draw()

        self.tabWidget.addTab(self.tab_4, "Thống Kê")

        # ===== TAB 5: GIẢM GIÁ =====
        self.tab_5 = QtWidgets.QWidget(); self.tab_5.setObjectName("tab_5")
        self.tabWidget_2 = QtWidgets.QTabWidget(parent=self.tab_5)
        self.tabWidget_2.setGeometry(QtCore.QRect(0, 0, 940, 550)); self.tabWidget_2.setObjectName("tabWidget_2")
        self.tabPromotions = QtWidgets.QWidget(); self.tabPromotions.setObjectName("tabPromotions")
        self.tablePromotions = QtWidgets.QTableWidget(parent=self.tabPromotions)
        self.tablePromotions.setGeometry(QtCore.QRect(0, 50, 1200, 260))
        self.tablePromotions.setObjectName("tablePromotions")
        self.tablePromotions.setColumnCount(6); self.tablePromotions.setRowCount(0)
        for i, t in enumerate(["Mã","Loại","Giá Trị","Đơn tối thiểu","Hết Hạn","Giới Hạn"]):
            it = QtWidgets.QTableWidgetItem(); it.setText(t)
            self.tablePromotions.setHorizontalHeaderItem(i, it)
        self.txtCode = QtWidgets.QLineEdit(parent=self.tabPromotions)
        self.txtCode.setGeometry(QtCore.QRect(80, 5, 181, 36)); self.txtCode.setObjectName("txtCode")
        self.comboType = QtWidgets.QComboBox(parent=self.tabPromotions)
        self.comboType.setGeometry(QtCore.QRect(10, 330, 131, 31)); self.comboType.setObjectName("comboType")
        self.comboType.addItem("PERCENT"); self.comboType.addItem("FIXED")
        self.spinValue = QtWidgets.QDoubleSpinBox(parent=self.tabPromotions)
        self.spinValue.setGeometry(QtCore.QRect(10, 371, 131, 31))
        self.spinValue.setMaximum(1000000.0); self.spinValue.setObjectName("spinValue")
        self.spinMinOrder = QtWidgets.QDoubleSpinBox(parent=self.tabPromotions)
        self.spinMinOrder.setGeometry(QtCore.QRect(10, 411, 131, 31))
        self.spinMinOrder.setMaximum(10000000.0); self.spinMinOrder.setObjectName("spinMinOrder")
        self.dateExpiry = QtWidgets.QDateEdit(parent=self.tabPromotions)
        self.dateExpiry.setGeometry(QtCore.QRect(170, 330, 161, 31))
        self.dateExpiry.setCalendarPopup(True); self.dateExpiry.setObjectName("dateExpiry")
        self.spinLimit = QtWidgets.QSpinBox(parent=self.tabPromotions)
        self.spinLimit.setGeometry(QtCore.QRect(170, 371, 161, 31))
        self.spinLimit.setMaximum(10000); self.spinLimit.setObjectName("spinLimit")
        self.btnAddPromo = QtWidgets.QPushButton(parent=self.tabPromotions)
        self.btnAddPromo.setGeometry(QtCore.QRect(480, 330, 111, 41)); self.btnAddPromo.setObjectName("btnAddPromo")
        self.btnDeletePromo = QtWidgets.QPushButton(parent=self.tabPromotions)
        self.btnDeletePromo.setGeometry(QtCore.QRect(650, 330, 111, 41)); self.btnDeletePromo.setObjectName("btnDeletePromo")
        self.tabWidget_2.addTab(self.tabPromotions, "Khuyến mãi")
        self.tabWidget.addTab(self.tab_5, "Giảm Giá")

        # ===== TAB 6: NHÀ CUNG CẤP =====
        self.tab_6 = QtWidgets.QWidget(); self.tab_6.setObjectName("tab_6")

        # Tìm kiếm
        self.txtSearchSupplier = QtWidgets.QLineEdit(parent=self.tab_6)
        self.txtSearchSupplier.setGeometry(QtCore.QRect(10, 8, 220, 30))
        self.txtSearchSupplier.setObjectName("txtSearchSupplier")
        self.btnSearchSupplier = QtWidgets.QPushButton(parent=self.tab_6)
        self.btnSearchSupplier.setGeometry(QtCore.QRect(240, 8, 80, 30))
        self.btnSearchSupplier.setObjectName("btnSearchSupplier")

        # Bảng NCC
        self.tableSuppliers = QtWidgets.QTableWidget(parent=self.tab_6)
        self.tableSuppliers.setGeometry(QtCore.QRect(0, 45, 1200, 185))
        self.tableSuppliers.setObjectName("tableSuppliers")
        self.tableSuppliers.setColumnCount(5); self.tableSuppliers.setRowCount(0)
        for i, t in enumerate(["Tên NCC","SĐT","Email","Địa chỉ","Mặt hàng cung cấp"]):
            it = QtWidgets.QTableWidgetItem(); it.setText(t)
            self.tableSuppliers.setHorizontalHeaderItem(i, it)

        # Form NCC - hàng 1
        y0 = 240
        for txt, x in [("Tên NCC:", 10), ("SĐT:", 260), ("Email:", 430)]:
            lb = QtWidgets.QLabel(parent=self.tab_6)
            lb.setGeometry(QtCore.QRect(x, y0+3, 75, 22)); lb.setText(txt)
            lb.setStyleSheet("font-size:12px;")
        self.txtSupplierName = QtWidgets.QLineEdit(parent=self.tab_6)
        self.txtSupplierName.setGeometry(QtCore.QRect(78, y0, 170, 28)); self.txtSupplierName.setObjectName("txtSupplierName")
        self.txtSupplierPhone = QtWidgets.QLineEdit(parent=self.tab_6)
        self.txtSupplierPhone.setGeometry(QtCore.QRect(295, y0, 125, 28)); self.txtSupplierPhone.setObjectName("txtSupplierPhone")
        self.txtSupplierEmail = QtWidgets.QLineEdit(parent=self.tab_6)
        self.txtSupplierEmail.setGeometry(QtCore.QRect(472, y0, 200, 28)); self.txtSupplierEmail.setObjectName("txtSupplierEmail")

        # Form NCC - hàng 2
        y1 = y0 + 36
        for txt, x in [("Địa chỉ:", 10), ("Mặt hàng:", 430)]:
            lb = QtWidgets.QLabel(parent=self.tab_6)
            lb.setGeometry(QtCore.QRect(x, y1+3, 85, 22)); lb.setText(txt)
            lb.setStyleSheet("font-size:12px;")
        self.txtSupplierAddress = QtWidgets.QLineEdit(parent=self.tab_6)
        self.txtSupplierAddress.setGeometry(QtCore.QRect(78, y1, 340, 28)); self.txtSupplierAddress.setObjectName("txtSupplierAddress")
        self.txtSupplierProducts = QtWidgets.QLineEdit(parent=self.tab_6)
        self.txtSupplierProducts.setGeometry(QtCore.QRect(515, y1, 415, 28)); self.txtSupplierProducts.setObjectName("txtSupplierProducts")

        # Nút CRUD NCC
        y2 = y1 + 38
        self.btnAddSupplier = QtWidgets.QPushButton(parent=self.tab_6)
        self.btnAddSupplier.setGeometry(QtCore.QRect(10, y2, 90, 28)); self.btnAddSupplier.setObjectName("btnAddSupplier")
        self.btnUpdateSupplier = QtWidgets.QPushButton(parent=self.tab_6)
        self.btnUpdateSupplier.setGeometry(QtCore.QRect(108, y2, 90, 28)); self.btnUpdateSupplier.setObjectName("btnUpdateSupplier")
        self.btnDeleteSupplier = QtWidgets.QPushButton(parent=self.tab_6)
        self.btnDeleteSupplier.setGeometry(QtCore.QRect(206, y2, 90, 28)); self.btnDeleteSupplier.setObjectName("btnDeleteSupplier")
        self.btnClearSupplierForm = QtWidgets.QPushButton(parent=self.tab_6)
        self.btnClearSupplierForm.setGeometry(QtCore.QRect(304, y2, 90, 28)); self.btnClearSupplierForm.setObjectName("btnClearSupplierForm")
        self.btnViewImportHistory = QtWidgets.QPushButton(parent=self.tab_6)
        self.btnViewImportHistory.setGeometry(QtCore.QRect(402, y2, 130, 28)); self.btnViewImportHistory.setObjectName("btnViewImportHistory")

        # Đường kẻ phân cách
        line = QtWidgets.QFrame(parent=self.tab_6)
        line.setGeometry(QtCore.QRect(0, y2+36, 940, 2))
        line.setFrameShape(QtWidgets.QFrame.Shape.HLine)
        line.setStyleSheet("color:#bdc3c7;")

        # Tiêu đề phần nhập kho
        y3 = y2 + 46
        lbl_imp = QtWidgets.QLabel(parent=self.tab_6)
        lbl_imp.setGeometry(QtCore.QRect(10, y3, 250, 22))
        lbl_imp.setText("📦  NHẬP HÀNG VÀO KHO")
        lbl_imp.setStyleSheet("font-size:13px; font-weight:bold; color:#27ae60;")

        # Hàng nhập kho
        y4 = y3 + 30
        for txt, x in [("Chọn sách:", 10), ("Số lượng:", 395), ("Giá nhập:", 560)]:
            lb = QtWidgets.QLabel(parent=self.tab_6)
            lb.setGeometry(QtCore.QRect(x, y4+4, 85, 22)); lb.setText(txt)
            lb.setStyleSheet("font-size:12px;")

        self.comboImportBook = QtWidgets.QComboBox(parent=self.tab_6)
        self.comboImportBook.setGeometry(QtCore.QRect(82, y4, 300, 30))
        self.comboImportBook.setObjectName("comboImportBook")

        self.spinImportQty = QtWidgets.QSpinBox(parent=self.tab_6)
        self.spinImportQty.setGeometry(QtCore.QRect(460, y4, 90, 30))
        self.spinImportQty.setMinimum(1); self.spinImportQty.setMaximum(99999)
        self.spinImportQty.setObjectName("spinImportQty")

        self.spinImportPrice = QtWidgets.QDoubleSpinBox(parent=self.tab_6)
        self.spinImportPrice.setGeometry(QtCore.QRect(628, y4, 130, 30))
        self.spinImportPrice.setMaximum(999999999.0)
        self.spinImportPrice.setObjectName("spinImportPrice")

        self.btnImportStock = QtWidgets.QPushButton(parent=self.tab_6)
        self.btnImportStock.setGeometry(QtCore.QRect(770, y4, 155, 30))
        self.btnImportStock.setObjectName("btnImportStock")

        self.tabWidget.addTab(self.tab_6, "Nhà Cung Cấp")
        # ===== END TAB 6 =====

        # ===== TAB 7: DANH MỤC THỂ LOẠI =====
        self.tab_7 = QtWidgets.QWidget()
        self.tab_7.setObjectName("tab_7")

        # Main layout
        layout_7 = QtWidgets.QVBoxLayout(self.tab_7)
        layout_7.setContentsMargins(10, 10, 10, 10)
        layout_7.setSpacing(10)

        # Title
        lbl_title = QtWidgets.QLabel("QUẢN LÝ DANH MỤC THỂ LOẠI TRUYỆN")
        font_title = lbl_title.font()
        font_title.setPointSize(14)
        font_title.setBold(True)
        lbl_title.setFont(font_title)
        lbl_title.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        layout_7.addWidget(lbl_title)

        # Top section: Add new book with full details
        layout_top = QtWidgets.QGridLayout()
        layout_top.setHorizontalSpacing(12)
        layout_top.setVerticalSpacing(8)

        lbl_book_title = QtWidgets.QLabel("Tên sách:")
        self.cmbNewBookTitle = QtWidgets.QComboBox()
        self.cmbNewBookTitle.setMinimumWidth(220)
        self.cmbNewBookTitle.setEditable(True)
        self.cmbNewBookTitle.lineEdit().setPlaceholderText("Chọn tên sách...")

        lbl_book_category = QtWidgets.QLabel("Thể loại:")
        self.cmbNewBookCategory = QtWidgets.QComboBox()
        self.cmbNewBookCategory.setMinimumWidth(180)

        lbl_book_author = QtWidgets.QLabel("Tác giả:")
        self.cmbNewBookAuthor = QtWidgets.QComboBox()
        self.cmbNewBookAuthor.setMinimumWidth(220)
        self.cmbNewBookAuthor.setEditable(True)
        self.cmbNewBookAuthor.lineEdit().setPlaceholderText("Chọn tác giả...")

        lbl_book_publisher = QtWidgets.QLabel("NXB:")
        self.txtNewBookPublisher = QtWidgets.QLineEdit()
        self.txtNewBookPublisher.setPlaceholderText("Nhập nhà xuất bản...")

        lbl_price_sale = QtWidgets.QLabel("Giá bán:")
        self.spinNewBookPrice = QtWidgets.QSpinBox()
        self.spinNewBookPrice.setMaximum(999999999)
        self.spinNewBookPrice.setMinimum(0)

        lbl_price_rental = QtWidgets.QLabel("Giá thuê:")
        self.spinNewBookRental = QtWidgets.QSpinBox()
        self.spinNewBookRental.setMaximum(999999999)
        self.spinNewBookRental.setMinimum(0)

        lbl_stock = QtWidgets.QLabel("Tồn kho:")
        self.spinNewBookStock = QtWidgets.QSpinBox()
        self.spinNewBookStock.setMaximum(999999)
        self.spinNewBookStock.setMinimum(0)

        self.btnAddNewCategory = QtWidgets.QPushButton("THÊM MỚI")
        self.btnAddNewCategory.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                padding: 8px 20px;
                border: none;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        self.btnAddNewCategory.setMaximumWidth(120)

        self.btnEditNewCategory = QtWidgets.QPushButton("SỬA")
        self.btnEditNewCategory.setStyleSheet("""
            QPushButton {
                background-color: #f39c12;
                color: white;
                padding: 8px 20px;
                border: none;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #e67e22;
            }
        """)
        self.btnEditNewCategory.setMaximumWidth(120)

        layout_top.addWidget(lbl_book_title, 0, 0)
        layout_top.addWidget(self.cmbNewBookTitle, 0, 1)
        layout_top.addWidget(lbl_book_category, 0, 2)
        layout_top.addWidget(self.cmbNewBookCategory, 0, 3)

        layout_top.addWidget(lbl_book_author, 1, 0)
        layout_top.addWidget(self.cmbNewBookAuthor, 1, 1)
        layout_top.addWidget(lbl_book_publisher, 1, 2)
        layout_top.addWidget(self.txtNewBookPublisher, 1, 3)

        layout_top.addWidget(lbl_price_sale, 2, 0)
        layout_top.addWidget(self.spinNewBookPrice, 2, 1)
        layout_top.addWidget(lbl_price_rental, 2, 2)
        layout_top.addWidget(self.spinNewBookRental, 2, 3)

        layout_top.addWidget(lbl_stock, 3, 0)
        layout_top.addWidget(self.spinNewBookStock, 3, 1)
        layout_top.addWidget(self.btnEditNewCategory, 3, 2)
        layout_top.addWidget(self.btnAddNewCategory, 3, 3)

        layout_7.addLayout(layout_top)

        # Bulk add categories section
        lbl_bulk_categories = QtWidgets.QLabel("Thêm nhiều thể loại (mỗi dòng 1 thể loại):")
        self.txtBulkCategories = QtWidgets.QTextEdit()
        self.txtBulkCategories.setPlaceholderText("Nhập mỗi thể loại trên một dòng...")
        self.txtBulkCategories.setFixedHeight(80)

        self.btnAddBulkCategories = QtWidgets.QPushButton("THÊM THỂ LOẠI")
        self.btnAddBulkCategories.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                padding: 8px 20px;
                border: none;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #219150;
            }
        """)
        self.btnAddBulkCategories.setMaximumWidth(140)

        layout_bulk = QtWidgets.QHBoxLayout()
        layout_bulk.addWidget(lbl_bulk_categories)
        layout_bulk.addWidget(self.txtBulkCategories)
        layout_bulk.addWidget(self.btnAddBulkCategories)
        layout_7.addLayout(layout_bulk)

        # Table for categories
        self.tableCategoryList = QtWidgets.QTableWidget()
        self.tableCategoryList.setColumnCount(7)
        self.tableCategoryList.setHorizontalHeaderLabels([
            "Tên sách", "Thể loại", "Tác giả", "NXB", "Giá bán", "Giá thuê", "Tồn kho"
        ])
        self.tableCategoryList.setSelectionBehavior(
            QtWidgets.QTableWidget.SelectionBehavior.SelectRows
        )
        self.tableCategoryList.setEditTriggers(
            QtWidgets.QTableWidget.EditTrigger.NoEditTriggers
        )
        hdr = self.tableCategoryList.horizontalHeader()
        hdr.setDefaultAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        for col in range(7):
            hdr.setSectionResizeMode(col, QtWidgets.QHeaderView.ResizeMode.Stretch)
        hdr.setStretchLastSection(True)
        self.tableCategoryList.setColumnWidth(0, 270)
        self.tableCategoryList.setColumnWidth(1, 140)
        self.tableCategoryList.setColumnWidth(2, 150)
        self.tableCategoryList.setColumnWidth(3, 140)
        self.tableCategoryList.setColumnWidth(4, 120)
        self.tableCategoryList.setColumnWidth(5, 120)
        self.tableCategoryList.setColumnWidth(6, 90)
        self.tableCategoryList.verticalHeader().setVisible(False)
        self.tableCategoryList.setAlternatingRowColors(True)
        self.tableCategoryList.setWordWrap(False)
        self.tableCategoryList.setShowGrid(False)
        self.tableCategoryList.horizontalHeader().setHighlightSections(False)
        layout_7.addWidget(self.tableCategoryList)

        # Bottom section: Edit / Delete buttons
        layout_bottom = QtWidgets.QHBoxLayout()

        self.btnEditCategory = QtWidgets.QPushButton("CẬP NHẬT")
        self.btnEditCategory.setStyleSheet("""
            QPushButton {
                background-color: #f39c12;
                color: white;
                padding: 8px 20px;
                border: none;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #e67e22;
            }
        """)
        
        self.btnDeleteCategory = QtWidgets.QPushButton("XÓA")
        self.btnDeleteCategory.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                padding: 8px 20px;
                border: none;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)

        self.btnRefreshCategory = QtWidgets.QPushButton("LÀM MỚI")
        self.btnRefreshCategory.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                padding: 8px 20px;
                border: none;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)

        layout_bottom.addWidget(self.btnEditCategory)
        layout_bottom.addWidget(self.btnDeleteCategory)
        layout_bottom.addWidget(self.btnRefreshCategory)
        layout_bottom.addStretch()
        layout_7.addLayout(layout_bottom)

        self.tabWidget.addTab(self.tab_7, "Danh Mục Thể Loại")
        # ===== END TAB 7 =====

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
        MainWindow.setWindowTitle("Quản lý hệ thống")
        self.label.setText("QUẢN LÝ HỆ THỐNG")
        self.btnAddBook.setText("THÊM")
        self.btnUpdateBook.setText("CẬP NHẬT")
        self.btnDeleteBook.setText("XÓA")
        self.btnSearchBook.setText("TÌM KIẾM")
        self.btnLogout.setText("ĐĂNG XUẤT")
        self.btnLoadDetail.setText("XEM TẤT CẢ")
        self.btnViewHistory.setText("LỊCH SỬ")
        self.btnDeleteCustomer.setText("XÓA")
        self.btnUpdateCustomer.setText("CẬP NHẬT")
        self.btnSearchCustomer.setText("TÌM KIẾM")
        self.btnViewLoad.setText("LÀM MỚI")
        self.btnSearchStaff.setText("TÌM KIẾM")
        self.btnAddStaff.setText("THÊM NHÂN VIÊN")
        self.btnEditStaff.setText("SỬA")
        self.btnLockStaff.setText("KHÓA")
        self.btnDeleteStaff.setText("XÓA")
        self.btnRefreshStaff.setText("LÀM MỚI")
        self.btnLoadRevenue.setText("TẢI DỮ LIỆU")
        self.btnAddPromo.setText("Thêm")
        self.btnDeletePromo.setText("Xóa")
        self.btnSearchSupplier.setText("TÌM")
        self.btnAddSupplier.setText("THÊM")
        self.btnUpdateSupplier.setText("SỬA")
        self.btnDeleteSupplier.setText("XÓA")
        self.btnClearSupplierForm.setText("LÀM MỚI")
        self.btnViewImportHistory.setText("LỊCH SỬ NHẬP")
        self.btnImportStock.setText("✔ NHẬP VÀO KHO")