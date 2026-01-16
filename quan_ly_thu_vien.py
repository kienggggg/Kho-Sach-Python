import requests # Gọi thư viện requests
from bs4 import BeautifulSoup # Gọi BeautifulSoup trong thư viện bs4
# Tạo khuôn
class ThuVien:
    # Hàm khởi tạo
    def __init__(self, ten_sach, gia_tien):
        self.ten_sach = ten_sach
        self.gia_tien = gia_tien
    # Hàm in thông tin
    def in_thong_tin(self):
        # In ra màn hình
        print(f"Sách: {self.ten_sach:<50} | Giá: {self.gia_tien}")
# Lấy dữ liệu        
duong_dan = "http://books.toscrape.com/"
phanhoi = requests.get(duong_dan)
# Kiểm tra đường truyền
if phanhoi.status_code == 200:
    # Chỉnh mã hóa tiếng Việt
    phanhoi.encoding = "utf-8"
    # Chuyển đổi dữ liệu thô
    soup = BeautifulSoup(phanhoi.text, "html.parser")
    # Tạo danh sách
    list_the_ten = soup.find_all("h3")
    list_the_gia = soup.find_all("p", class_ = "price_color")
    # Tạo một kho sách (list) để chứa các OBJECT (đối tượng) sách
    kho_sach = []
    for the_ten, the_gia in zip(list_the_ten, list_the_gia):
        phanhoi.encoding = "utf-8"
        ten = the_ten.get_text()
        # Làm sạch giá tiền
        gia_chu = the_gia.get_text()
        # Xóa kí tự '£' chỉ giữ lại số
        # Nếu bị lỗi kí tự lạ 'Â', dùng replace xử lý
        gia_sach_chu = gia_chu.replace("£", "").replace("Â", "")
        # Chuyển chữ sang giá số
        gia_so = float(gia_sach_chu)
        # Tạo đối tượng để lưu kho
        sach = ThuVien(ten, gia_so)
        # Thêm vào kho
        kho_sach.append(sach)
    # Tính toán (dựa trên danh sách OBJECT)
    print(f"Trong kho đang có {len(kho_sach)} cuốn sách!")
    print("-" * 60)
    tong_tien = 0
    for s in kho_sach:
       # In thông tin từng cuốn
       s.in_thong_tin()
       # Cộng dồn tiền
       tong_tien = tong_tien + s.gia_tien
    print("-" * 60)
    # :.2f nghĩa là làm tròn số sau dấu phẩy
    print(f"Tổng giá trị kho sách: £{tong_tien:.2f}")
else: 
    print("Không tìm thấy trang!")