order_list = ["GE001", "GE002", "GE003"]
choice = 1
while choice != 4:
    choice = input("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình

Nhập lựa chọn: 
                       """)
    match choice:
        case "1":
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống. ")
            else: 
                for i, order in enumerate():
                   print(f"{i+1}. {order}")
        case "2":
            new_order = input("Nhập mã đơn hàng mới: ")
            new_order = new_order.upper().strip()
            order_list.append(new_order)
        case "3":
            remove_order = input("Nhập mã cần xóa: ").strip().upper()
            if remove_order in order_list:
                order_list.remove(remove_order)
                print("Xóa thành công! ")
            else:
                print("Không tìm thấy mã đơn hàng!")
       
        case "4":
            print("Thoát chương trình")
            
        case _:
            print("Lựa chọn không hợp lệ")
    