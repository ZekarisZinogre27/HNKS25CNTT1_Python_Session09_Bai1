# 1. Code cũ
"""
# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[1] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
delivery_orders.remove(3)

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)
"""

# 2. Phân tích
"""
Sau khi chạy dòng lệnh `delivery_orders.insert(0, "GE000")`, danh sách phần tử "GE000" được chèn vào đầu hàng.
Tất cả các phần tử cũ bị dịch lùi về phía sau (sang phải) 1 vị trí. Danh sách lúc này biến thành:
    ['GE000', 'GE001', 'GE002', 'GE003-CANCEL', 'GE004']

Dòng `delivery_orders[1] = "GE002-UPDATED"` sửa sai đơn hàng cần cập nhật vì sau khi chèn "GE000", đơn
hàng "GE002" đã bị đẩy xuống vị trí Index 2. Vị trí Index 1 lúc này thuộc về "GE001". Lệnh trên đã vô
tình sửa nhầm "GE001" và làm mất đơn hàng này khỏi hệ thống.

Dòng `delivery_orders.remove(3)` gây lỗi vì Hệ thống báo lỗi đi tìm số 3 trong danh sách mà không có.
Mà phương thức remove() xóa theo GIÁ TRỊ (value) chứ không phải vị trí (index). 
Nên lệnh đúng phải là: delivery_orders.remove("GE003-CANCEL")

pop() cắt phần tử cuối cùng ra khỏi danh sách và trả về giá trị của phần tử đó.
Chương trình bị lỗi NameError vì lập trình viên quên gán giá trị trả về của pop() vào biến 
transferred_order, khiến biến này chưa được tạo ra trong bộ nhớ.
Nên lệnh đúng phải là: transferred_order = delivery_orders.pop()
"""

# 3. Code mới (Cho code cũ vào trong """""" để chạy code mới)

# Khởi tạo lại danh sách gốc ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
print("--- QUÁ TRÌNH XỬ LÝ ĐƠN HÀNG GRAB EXPRESS ---")

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Cập nhật mã "GE002" ở Index 2
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
delivery_orders.remove("GE003-CANCEL")

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)

# Muốn test từng chức năng 1 có thể dùng thêm while True: và cho các lựa chọn bằng cách đặt choice ra thành 5 chức năng để test.