print(" HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ")

new_employee_quantity = 0

while new_employee_quantity <= 0:

    new_employee_quantity = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))

    if new_employee_quantity <= 0:
        print("[LỖI] Số lượng không hợp lệ!")
        print("Vui lòng nhập một số lớn hơn 0.")

print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {new_employee_quantity} nhân sự mới!")

print("CHƯƠNG TRÌNH KẾT THÚC ")

# 1. PHÂN TÍCH INPUT / OUTPUT:
#    - Dữ liệu đầu vào (Input): Nhập từ bàn phím qua hàm input(). Bản chất dữ liệu này 
#      luôn là một chuỗi ký tự (String). Hệ thống Backend cần thực hiện ép kiểu sang 
#      số nguyên (Integer) để thực hiện các phép so sánh số học.
#    - Dữ liệu đầu ra mong đợi (Output):
#      + Trường hợp vi phạm (Số lượng <= 0): Hiển thị cảnh báo lỗi, giữ người dùng 
#        lại trong vòng lặp để bắt nhập lại từ đầu.
#      + Trường hợp hợp lệ (Số lượng > 0): Thoát vòng lặp, hiển thị thông báo 
#        "Ghi nhận thành công" kèm số lượng cụ thể để phòng IT làm căn cứ cấp phát laptop.

# 2. ĐỀ XUẤT 2 GIẢI PHÁP TẠO VÒNG LẶP XÁC THỰC (VALIDATION LOOP):
#    - Giải pháp 1: Vòng lặp vô hạn kiểm soát bằng điều kiện 'while True' + lệnh 'break'.
#      + Cách hoạt động: Cho vòng lặp chạy liên tục không điều kiện. Bên trong nhận dữ liệu 
#        và kiểm tra. Nếu dữ liệu đúng (số dương), dùng lệnh 'break' để chủ động bẻ gãy vòng lặp.
#    - Giải pháp 2: Vòng lặp kiểm soát bằng biến cờ hiệu (Sentinel / Flag variable).
#      + Cách hoạt động: Khai báo một biến trạng thái logic ban đầu (ví dụ: is_valid = False). 
#        Vòng lặp sẽ chạy chừng nào biến này còn là False. Khi HR nhập đúng số dương, ta lật 
#        giá trị cờ hiệu thành True để vòng lặp tự kết thúc ở chu kỳ tiếp theo.

# 3. BẢNG SO SÁNH VÀ ĐÁNH GIÁ:
#    -----------------------------------------------------------------------------
#    | Tiêu chí          | Giải pháp 1 (while True + break) | Giải pháp 2 (Biến Flag)     |
#    -----------------------------------------------------------------------------
#    | Độ ngắn gọn       | Tối ưu hơn. Không cần tạo biến | Dài dòng hơn. Bắt buộc phải |
#    | của code          | trung gian trước vòng lặp.       | khai báo biến ngoài vòng lặp|
#    -----------------------------------------------------------------------------
#    | Mức độ dễ hiểu    | Rất tự nhiên. Đọc hiểu theo luồng| Kém tự nhiên hơn. Phải theo |
#    | (Gần ngôn ngữ TN) | "Cứ làm, nếu đúng thì dừng".     | dõi trạng thái thay đổi flag|
#    -----------------------------------------------------------------------------

# 4. CHỐT LỰA CHỌN:
#    - Chọn GIẢI PHÁP 1 (while True kết hợp break).
#    - Lý do: Đây là mô thức (design pattern) chuẩn mực, kinh điển của Python khi xử lý 
#      xác thực dữ liệu đầu vào. Nó giúp mã nguồn tinh gọn, không tạo biến thừa trong bộ nhớ
#      và thể hiện tư duy chặn bẫy dữ liệu ngay tại cửa ngõ một cách trực quan nhất.