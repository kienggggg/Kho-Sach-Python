import sqlite3
# Kết nối với kho
ket_noi = sqlite3.connect("kho_sach.db")
# Tạo cánh tay robot
robot = ket_noi.cursor()
# Tạo lệnh xem bảng
sql_xem = "SELECT * FROM bang_sach"
# Ra lệnh cho robot thực hiện lệnh xem bảng trong kho
robot.execute(sql_xem)
# Mang hết nội dung đã xem trong bảng về
danh_sach_sach = robot.fetchall()
# In ra số cuốn sách đã lưu trong kho
print(f"Tìm thấy {len(danh_sach_sach)} cuốn sách trong kho")
print("-" * 60)
# Tạo vòng lặp để lấy tên sách
for stt, ten, gia in danh_sach_sach:
    # Lấy giá trị của 'ten' để in
    print(f"Sách '{ten}' đang ở trong kho!")
# Đóng kết nối với kho
ket_noi.close()