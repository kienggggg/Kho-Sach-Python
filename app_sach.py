from flask import Flask, render_template, request # Từ framework flask gọi các thư viện
import sqlite3
# Khởi tạo ứng dụng flask
app = Flask(__name__)
# Tạo đường dẫn (Router)
# Khi ai đó vào trang chủ '/'  thì hàm này sẽ chạy
@app.route('/')
def trang_chu():
    # BƯỚC 1: KẾT NỐI DATABASE
    ket_noi = sqlite3.connect("kho_sach.db")
    robot = ket_noi.cursor()
    # BƯỚC 2: LẤY DỮ LIỆU
    # Hứng từ khóa mà trình duyệt gửi lên
    # requests.args.get('tên_iput_bên_html')
    tu_khoa = request.args.get('tim_kiem')
    if tu_khoa:
        #---Trường hợp có tìm kiếm---
        print(f"Khách đang tìm: {tu_khoa}")
        # Câu lệnh sql tìm kiếm gần đúng (LIKE)
        sql = "SELECT * FROM bang_sach WHERE ten_sach LIKE ?"
        # Dấu '%' nghĩa là: tìm bất cứ thứ gì liên quan đến từ khóa
        # Ví dụ: %Mèn% sẽ tìm ra 'Dế Mèn'
        du_lieu_tim = ('%' + tu_khoa + '%',)
        robot.execute(sql, du_lieu_tim)
    else:
        #---Trường hợp không tìm gì (hiện hết danh sách)
        sql_xem = "SELECT * FROM bang_sach"
        robot.execute(sql_xem)
    du_lieu = robot.fetchall() # Lấy danh sách các cuốn sách về
    ket_noi.close() # Đóng kết nối
    # Gửi dữ liệu sang cho HTML
    # render_template(tên_file_html, tên_biến_bên_html = dữ_liệu_của_python)
    return render_template(
        "danh_sach.html",
        danh_sach_gui_sang = du_lieu,
        so_luong = len(du_lieu)
    )
# Chạy server
if __name__ == "__main__":
    # debug = True giúp tự động load lại khi sửa code
    app.run(debug = True, port = 5000)
