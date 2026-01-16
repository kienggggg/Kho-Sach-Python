import sqlite3
# 1.KẾT NỐI ĐẾN KHO (Nếu chưa có chương trình sẽ tự tạo)
ket_noi = sqlite3.connect("kho_sach.db") # Tạo file kho_sach.db và kết nối 
# 2. TẠO CON TRỎ (CURSOR) - Giống như 1 cánh tay robot
# Chương trình không làm việc trực tiếp với kho, mà con robot này sẽ làm
robot = ket_noi.cursor()
# 3. RA LỆNH: XÂY DỰNG KHO (CREATE TABLE)
# Lệnh spl viết trong 3 lần ngoặc kép """...."""
# IF NOT EXISTS: Nếu chưa có bảng thì mới tạo, có rồi thì thôi
sql_taobang = """
    CREATE TABLE IF NOT EXISTS bang_sach(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ten_sach TEXT,
        gia_tien REAL
    )
"""
robot.execute(sql_taobang) # robot thực thi lệnh
print("Đã tạo bảng thành công (hoặc bảng đã tồn tại)!")
# 4. RA LỆNH: NHẬP HÀNG (INSERT)
sql_them_sach = """
    INSERT INTO bang_sach(ten_sach, gia_tien)
    VALUES (?, ?)
"""
# Dấu '?' là để điền dữ liệu vào (nếu điền thẳng hacker có thể trực tiếp chèn mã độc vào)
# Tạo dữ liệu thử nghiệm
du_lieu = ("Dế mèn phiêu lưu ký", 500000)
robot.execute(sql_them_sach, du_lieu)
print("Đã thêm sách 'Dế mèn phiêu lưu ký' vào kho!")
# 5. QUAN TRỌNG: CHỐT ĐƠN (COMMIT)
# Nếu không có lệnh này, dữ liệu chỉ nằm trên ram, tắt máy là mất hết
ket_noi.commit()
# 6. Đóng kết nối
ket_noi.close()