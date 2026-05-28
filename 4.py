order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("""===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
    1. Hiển thị danh sách đơn hàng
    2. Cập nhật danh sách đơn hàng
    3. Thống kê đơn hàng theo trạng thái
    4. Thoát chương trình""")
    try:
        choice = int(input("Chọn 1 - 4: "))
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    match choice:
        case 1:
            if order_list:
                print("Danh sách đơn hàng hiện tại:")
                for i, order in enumerate(order_list, start=1):
                    print(f"{i}. {order}")
            else:
                print("Danh sách đơn hàng hiện đang trống.")

        case 2:
            while True:
                print("""----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
        1. Thêm đơn hàng mới
        2. Sửa đơn hàng theo vị trí
        3. Xóa đơn hàng theo vị trí
        4. Quay lại menu chính""")
                try:
                    sub_choice = int(input("Chọn 1 - 4: "))
                except ValueError:
                    print("Lựa chọn không hợp lệ!")
                    continue

                match sub_choice:
                    case 1:  # Thêm đơn hàng mới
                        code = input("Nhập mã đơn hàng: ").strip().upper()
                        status = input("Nhập trạng thái đơn hàng: ").strip().upper()
                        order_list.append(f"{code} - {status}")
                        print("Đã thêm đơn hàng mới.")

                    case 2:  # Sửa đơn hàng theo vị trí
                        try:
                            pos = int(input("Nhập vị trí cần sửa: "))
                        except ValueError:
                            print("Vị trí không hợp lệ!")
                            continue
                        if 1 <= pos <= len(order_list):
                            code = input("Nhập mã đơn hàng mới: ").strip().upper()
                            status = input("Nhập trạng thái mới: ").strip().upper()
                            order_list[pos-1] = f"{code} - {status}"
                            print("Đã cập nhật đơn hàng.")
                        else:
                            print("Không tồn tại đơn hàng ở vị trí này!")
                            
                    case 3:  # Xóa đơn hàng theo vị trí
                        try:
                            pos = int(input("Nhập vị trí cần xóa: "))
                        except ValueError:
                            print("Vị trí không hợp lệ!")
                            continue
                        if 1 <= pos <= len(order_list):
                            removed = order_list.pop(pos-1)
                            print(f"Đã xóa đơn hàng: {removed}")
                        else:
                            print("Không tồn tại đơn hàng ở vị trí này!")
                            
                    case 4:  # Quay lại menu chính
                        break
                    case _:  # Nhập sai lựa chọn trong menu phụ
                        print("Lựa chọn không hợp lệ!")
                        
        case 3:
            pending = 0
            delivering = 0
            completed = 0
            cancelled = 0
            others = 0
            
            for order in order_list:
                # Kiểm tra chuỗi có chứa ký tự phân tách " - "  để tránh crash
                if " - " in order:
                    # Dùng rsplit cắt 1 lần từ bên phải sang để lấy đúng phần trạng thái
                    _, status = order.rsplit(" - ", 1)
                    status = status.strip().upper()
                    # if/elif cơ bản để cộng dồn
                    if status == "PENDING":
                        pending += 1
                    elif status == "DELIVERING":
                        delivering += 1
                    elif status == "COMPLETED":
                        completed += 1
                    elif status == "CANCELLED":
                        cancelled += 1
                    else:
                        others += 1
                else:
                    others += 1 # Trường hợp chuỗi bị lỗi cấu trúc dữ liệu
            print("===== THỐNG KÊ ĐƠN HÀNG =====")
            print(f"PENDING: {pending}")
            print(f"DELIVERING: {delivering}")
            print(f"COMPLETED: {completed}")
            print(f"CANCELLED: {cancelled}")
            if others > 0:
                print(f"OTHERS (Trạng thái khác): {others}")
                
            print("Tổng số đơn hàng:", len(order_list))
            
        case 4:
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")