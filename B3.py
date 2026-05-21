import sys
# 1. PHÂN TÍCH INPUT/OUTPUT:
# --------------------------------------------------------------------------------
# * Input (Dữ liệu đầu vào):
#     - Số lượng lớp học (class_room): Kiểu số nguyên (int).
#     - Số hàng ghế của từng phòng (chair_row): Kiểu số nguyên (int).
#     - Số ghế trên mỗi hàng (chair_col): Kiểu số nguyên (int).

# * Output (Dữ liệu đầu ra mong đợi):
#     - Thông báo lỗi và dừng chương trình nếu dữ liệu không hợp lệ:
#         + Nhập sai kiểu dữ liệu (ký tự, số thực...).
#         + Giá trị nhập vào là số âm (< 0).
#         + Kích thước phòng quá lớn (> 10 hàng hoặc > 10 ghế).
#     - Sơ đồ chỗ ngồi trực quan của từng phòng học: 
#         + Được biểu diễn bằng ma trận các ký tự "*" kích thước (chair_row x chair_col).


# 2. ĐỀ XUẤT GIẢI PHÁP:
# --------------------------------------------------------------------------------
# * Kiểm tra dữ liệu hợp lệ (Validation):
#     - Sử dụng khối `try...except ValueError` để xử lý ngoại lệ khi người dùng 
#       nhập sai kiểu dữ liệu cấu trúc số nguyên.
#     - Sử dụng các câu lệnh điều kiện `if...elif` để giới hạn miền giá trị:
#         + Không chấp nhận số âm nhằm đảm bảo tính thực tế của dữ liệu.
#         + Giới hạn tối đa 10 hàng và 10 ghế để tránh quá tải hiển thị.
#         + Sử dụng `sys.exit()` để dừng chương trình ngay lập tức khi gặp lỗi.

# * Cách sử dụng vòng lặp:
#     - Vòng lặp ngoài cùng (`for i`): Duyệt qua lần lượt từng phòng học từ 1 đến N.
#     - Vòng lặp lồng nhau (Nested Loops) xử lý in sơ đồ:
#         + Vòng lặp `for j`: Duyệt qua từng hàng ghế từ 1 đến `chair_row`.
#         + Vòng lặp `for q`: Duyệt qua từng cột từ 1 đến `chair_col` để in ký tự "*".
#         + Hàm `print()` rỗng đặt cuối mỗi hàng để ngắt dòng sang hàng tiếp theo.

# * Các bước thực hiện chương trình:
#     - Bước 1: Nhập số lượng lớp học -> Kiểm tra tính hợp lệ.
#     - Bước 2: Chạy vòng lặp qua từng lớp. Với mỗi lớp:
#         + Nhập số hàng và số ghế -> Kiểm tra điều kiện và giới hạn (<= 10).
#         + Sử dụng vòng lặp hai chiều để xuất ra sơ đồ ghế tương ứng.


# 3. THIẾT KẾ THUẬT TOÁN (PSEUDOCODE):
# --------------------------------------------------------------------------------
# START
#     TRY
#         NHẬP class_room
#         NẾU class_room < 0 THÌ
#             IN "Số lượng phòng không hợp lệ" và DỪNG
#     EXCEPT ValueError THÌ
#         IN "Vui lòng nhập đúng kiểu dữ liệu!" và DỪNG

#     LẶP i TỪ 1 ĐẾN class_room:
#         TRY
#             NHẬP chair_row, chair_col
#             NẾU chair_row < 0 HOẶC chair_col < 0 THÌ
#                 IN "Dữ liệu phòng học không hợp lệ!" và DỪNG
#             LÀM NGƯỢC LẠI NẾU chair_row > 10 HOẶC chair_col > 10 THÌ
#                 IN "Phòng quá lớn. Dừng nhập dữ liệu" và DỪNG
#         EXCEPT ValueError THÌ
#             IN "Vui lòng nhập đúng kiểu dữ liệu!" và DỪNG

#         # Luồng in ma trận ghế phòng i
#         LẶP j TỪ 1 ĐẾN chair_row:
#             LẶP q TỪ 1 ĐẾN chair_col:
#                 IN "*" (không xuống dòng)
#             IN dòng trống (xuống dòng)

try:
    class_room = int(input("Nhập số lớp học: "))
    if class_room < 0:
        print("Số lượng phòng không hợp lệ")
        sys.exit()
except ValueError:
    print("Vui lòng nhập đúng kiểu dữ liệu! ")

for i in range(1, class_room + 1):
    try:
        chair_row = int(input(f"Nhập số hàng ghế của từng phòng thứ {i}: "))
        chair_col = int(input("Nhập số ghế trên mỗi hàng: "))
        if chair_row < 0 or chair_col < 0:
            print("Dữ liệu phòng học không hợp lệ!")
            sys.exit()
        elif chair_row > 10 or chair_col > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            sys.exit()

    except ValueError:
        print("Vui lòng nhập đúng kiểu dữ liệu! ")
        sys.exit()

    for j in range(1, chair_row + 1):
        for q in range (1, chair_col + 1):
            print("*",end=" ")
        print()