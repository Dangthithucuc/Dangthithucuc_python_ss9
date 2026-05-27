express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
#thêm
express_orders.append("GE104")
#chèn
express_orders.insert(0, "GE100-FAST")
#sửa
express_orders[2] = "GE102-UPDATED"
#xóa
express_orders.remove("GE103-CANCEL")
#Lấy đơn hàng đầu tiên 
current_order = express_orders.pop()

print(f"Danh sách đơn hàng còn lại: {express_orders}")
print(f"Đơn hàng đang giao: {current_order}")
