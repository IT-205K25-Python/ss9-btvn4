# (1) Phân tích và thiết kế giải pháp (Bắt buộc)
#
# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.
# Input: 
# - Nhập lựa chọn người dùng (int)
# - Nhập mã đơn hàng (string), nhập trạng thái đơn hàng (string)
# - Nhập vị trí đơn hàng cần sửa (int)
# - Nhập vị trí đơn hàng cần xóa (int)
# - Nhập lựa chọn chức năng cập nhật đơn hàng (int)
# Output: 
# - Hiển thị menu
# - Hiển thị danh sách đơn hàng 
# - Hiển thị thống kê
# - Hiển thị thông báo khi lỗi

# Đề xuất giải pháp: Cách sử dụng các hàm, phương thức hợp lệ, kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình.
# Các hàm sử dụng:
# - Sử dụng hàm append để thêm đơn hàng vào cuối danh sách
# - Sử dụng hàm pop để xóa đi đơn hàng theo vị trí
# - Dùng hàm split để tách mã và trạng thái đơn hàng
# Các phương thức hợp lệ: append("<Tên đơn hàng>"), pop(<vị trí cần xóa>), split("-")
# CÁc bước thực hiện chương trình:
# - Nhập lựa chọn chức năng
# - Chức năng 1: In ra danh sách 
# - Chức năng 2: cập nhật đơn hàng
#   2.1: Thêm đơn hàng
#   2.2: Cập nhật đơn hàng
#   2.3: Xóa đơn hàng
#   2.4: Thoát tính năng
# - Chức năng 3: In thống kê
# - Chức năng 4: Thoát chương trình

# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.
# - Nhập chức năng muốn dùng (1-4)
# - Thực hiện in danh sách đơn hàng có sẵn ra
# - Thực hiện các tính năng của chức năng cập nhật đơn hàng 
#   - Thêm đơn hàng: Nhập vào mã và trạng thái đơn hàng, Chuẩn hóa các thông tin và đưa vào cuối danh sách
#   - Cập nhật đơn hàng: Nhập vào vị trí đơn hàng muốn sửa, sau đó kiểm tra vị tí có hợp lệ không nếu có thì chuẩn hóa và sửa thông tin còn nếu
#   không hợp lệ thì thông báo cập nhật không thành công
#   - Xóa đơn hàng: Nhập vào vị trí cần xóa sau đó kiểm tra vị trí đó có tồn tại hợp lệ không nếu có thì xóa còn khôgn thì in thông báo không
#   có đơn hàng ở vị trí đó
#   - Thoát tính năng 2: để trở về bảng chọn chức năng chính của chưogn trình
# - Thực hiện tách chuỗi và đếm để in ra thống kê
# - Thoát chương trình
# - Kiểm tra lỗi không hợp lệ với lựa chọn chức năng

# (2) Triển khai code
#
# Viết source code Python hoàn chỉnh.
#
# Xử lý các Edge cases đã nêu ở trên.
#
# Code phải sạch sẽ, dễ đọc, sử dụng snake_case cho tên biến và có comment. Chạy mượt mà với cả trường hợp hợp lệ và không hợp lệ.

order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print('''
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình
          ''')

    choice = int(input("> Nhập lựa chọn của bạn: "))

    match choice: 
        case 1:
            if(len(order_list) == 0):
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại: ")
                for index, value in enumerate(order_list):
                    print(f"{index}. {value}")
        case 2:
            print('''
----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
1. Thêm đơn hàng mới
2. Sửa đơn hàng theo vị trí
3. Xóa đơn hàng theo vị trí
4. Quay lại menu chính
                  ''')
            choice_update = int(input("Nhập tính năng cập nhật: "))
            match choice_update:
                case 1:
                    new_order_id = input("Nhâp mã đơn hàng: ").strip().upper()
                    new_order_status = input("Nhập trạng thái đơn hàng: ").strip().upper()
                    new_order = f"{new_order_id} - {new_order_status}"
                    order_list.append(new_order)
                case 2:
                    index = input("Nhập vào vị trí đơn hàng cần sửa: ")
                    if(not index.isdigit()):
                        print("Vị trí không hợp lệ!")
                        continue
                    index_int = int(index)
                    if(index_int > len(order_list) - 1):
                        print("Không tồn tại đơn hàng ở vị trí này!")
                        continue
                    else:
                        new_order_id = input("Nhâp mã đơn hàng: ").strip().upper()
                        new_order_status = input("Nhập trạng thái đơn hàng: ").strip().upper()
                        new_order = f"{new_order_id} - {new_order_status}"
                        order_list[index_int] = new_order
                case 3:
                    index_delete = input("Nhập vị trị đơn hàng cần xóa: ")
                    if(not index_delete.isdigit()):
                        print("Vị trí không hợp lệ!")
                        continue
                    index_int = int(index_delete)
                    if(index_int > len(order_list) - 1):
                        print("Không tồn tại đơn hàng ở vị trí này!")
                        continue
                    else:
                        order_list.pop(index_int)
                case 4:
                    print("Quay lại menu")
                    continue
                case _:
                    print("Tính năng không hợp lệ vui lòng chọn lại")
        case 3:
            count_cancel = 0
            count_complete = 0
            count_pending = 0
            count_delivering = 0
            for count in range(len(order_list)):
                new_order = order_list[count].split("-")
                status_order = new_order[1].strip()
                print(status_order)
                if(status_order == "CANCELLED"):
                    count_cancel += 1
                if(status_order == "COMPLETED"):
                    count_complete += 1
                if(status_order == "PENDING"):
                    count_pending += 1
                if(status_order == "DELIVERING"):
                    count_delivering += 1

            print(f'''
===== THỐNG KÊ ĐƠN HÀNG =====
PENDING: {count_pending}
DELIVERING: {count_delivering}
COMPLETED: {count_complete}
CANCELLED: {count_cancel}
Tổng số đơn hàng: {count_cancel + count_pending + count_complete + count_delivering}
                  ''')
        case 4:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ vui lòng chọn lại")
