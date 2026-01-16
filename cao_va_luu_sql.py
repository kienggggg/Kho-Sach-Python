import sqlite3 # Thêm thư viện sqlite3
import requests# Thêm thư viện requests
from bs4 import BeautifulSoup # Thêm BeautifulSoup trong thư viện bs4
# Kết nối kho
ket_noi = sqlite3.connect("kho_sach.db")
# Tạo cánh tay làm việc
robot = ket_noi.cursor()
print("Đang lấy dữ liệu")
# Lấy đường dẫn
url = "http://books.toscrape.com/"
# Lấy nội dung web
phanhoi = requests.get(url)
if phanhoi.status_code == 200:
    # Mã hóa đẻ chương trình hiểu tiếng việt
    phanhoi.encoding = "utf-8"
    # Chuyển đổi nội dung thô lấy được từ web
    soup = BeautifulSoup(phanhoi.text, "html.parser")
    # Tìm kiếm trong nội dung đã được dịch
    list_the_ten = soup.find_all("h3")
    list_the_gia = soup.find_all("p", class_ = "price_color")
    # Số lượng sách đếm được
    count = 0
    # Tạo vòng lặp lấy tên sách và giá tiền từ 2 danh sách
    for the_ten, the_gia in zip(list_the_ten, list_the_gia):
        # Lọc lấy tên
        ten = the_ten.get_text()
        # Lọc lấy giá tiền
        gia_chu = the_gia.get_text()     
        # Ép kiểu float
        gia_so = float(gia_chu.replace("£", "").replace("Â", ""))
        # Tạo lệnh dùng trong kho
        sql_them = """
            INSERT INTO bang_sach(ten_sach, gia_tien)
            VALUES (?, ?)
        """
        sach = (ten, gia_so)
        robot.execute(sql_them, sach)
        count += 1
        print(f"Đã thêm sách {ten}")
else:
    print("Không tìm thấy trang web!")
print("-" * 30)
print(f"Đã thêm {count} cuốn sách vào trong kho")
ket_noi.commit()
ket_noi.close() 