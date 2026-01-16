# 1. Tạo class thực tập sinh
class thuc_tap_sinh:
    # Hàm khởi tạo(Luôn chạy đầu tiên khi chạy đới tượng mới)
    # self đại diện cho 'chính tôi'(Đối tượng được khởi tạo)
    def __init__(self, ten, tuoi, vi_tri):
        self.ten = ten # Gán tên vào bộ nhớ
        self.tuoi = tuoi # Gán tuổi
        self.vi_tri = vi_tri # Gán vị trí(Web/AI)
    # Hành động(Phương thức - Method)
    def chao_hoi(self):
        print(f"Xin chào tôi tên là {self.ten}, năm nay {self.tuoi} tuổi")
    def lam_viec(self):
        print(f"--> {self.ten} đang code {self.vi_tri}")
    def bao_cao_tien_do(self):
        print(f"{self.ten} đã hoàn thành báo cáo ngày 12/1")
#-------Hết phần định nghĩa khuôn--------
# 2. Sử dụng khuôn để làm 'người thật' (object)
# Tạo thực tập sinh số 1
tts1 = thuc_tap_sinh("Nguyễn Văn A", 20, "Python Backend")
# Tạo thực tập sinh số 2
tts2 = thuc_tap_sinh("Trần THị B", 22, "Trí tuệ nhân tạo")
# 3. Ra lệnh hành động
tts1.chao_hoi()
tts1.lam_viec()
tts1.bao_cao_tien_do()
print("-" * 20)
tts2.chao_hoi()
tts2.lam_viec()