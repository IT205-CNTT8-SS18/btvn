orders = [

    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},

    {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}

]
status_dict = {
    '1': 'Paid',
    '2': 'Unpaid'
}
header = f"{'STT':<5} | {'ID':<5} | {'TÊN ĐẠI LÝ':<18} | {'GIÁ':<15} | {'TRẠNG THÁI':<15} |"

def handle_display(order_list):
    if not order_list:
        print("Hệ thống hiện chưa có đơn hàng nào!")
        return
    print("------ DANH SÁCH ĐƠN HÀNG ĐẠI LÝ -----")
    print(header)
    print("-" * len(header))
    for index, item in enumerate (order_list,start=1):
        
        print(f"{index:<5} | {item['id']:<5} | {item['name']:<18} | {item['price']:<15} | {item['status']:<15} |")
        
def add_order(order_list):
    print("---TẠO ĐƠN HÀNG MỚI---")
    new_id = input("Nhập id mới: ")
    for order in order_list:
        if order["id"] == new_id:
            print("Mã đơn hàng này đã tồn tại trong hệ thống!")
            return
    new_name = input("Nhập tên đại lý mới: ")
    new_price = int(input("Nhập giá (VND): "))
    
    
    new_order = {
        "id": new_id,
        "name": new_name,
        "price": new_price,
        "status": "Unpaid"
    }
    order_list.append(new_order)
    print(f"[Thành công]: Đơn hàng {new_id} đã được tạo thành công!!!")
    for index, item in enumerate (order_list,start=1):
        
        print(f"{index:<5} | {item['id']:<5} | {item['name']:<18} | {item['price']:<15} | {item['status']:<15} |")

def update_status(order_list):
    print("--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")

    find_id = input("Nhập mã đơn hàng cần cập nhật: ")

    for order in order_list:
        if order["id"] == find_id:
            print(f"Tìm thấy đơn hàng của {order['name']} (Giá trị: {order['price']})")
            if order['status'] == "Paid":
                print("Đơn hàng này đã được thanh toán trước đó!!!")
            else:
                order['status'] = "Paid"
                print(f"[Thành công]: Đơn hàng {order['id']} đã được cập nhật trạng thái ĐÃ THANH TOÁN!!!")
                print("------ DANH SÁCH ĐƠN HÀNG ĐẠI LÝ SAU KHI CẬP NHẬT TRẠNG THÁI -----")
                print(header)
                print("-" * len(header))
                for index, item in enumerate (order_list,start=1):
        
                    print(f"{index:<5} | {item['id']:<5} | {item['name']:<18} | {item['price']:<15} | {item['status']:<15} |")

            return
    print("Không tìm thấy đơn hàng!")      

def financial_reports(order_list):
    revenue = 0
    discount = 0
    discount_amount = 0

    for order in order_list:
        if order["status"] == "Paid":
            revenue += order["price"]

    if revenue >= 1000000:
        discount = 0.05
        discount_amount = revenue * discount
    else:
        discount = 0
        discount_amount = revenue * discount

    print("----- BÁO CÁO TÀI CHÍNH DOANH NGHIỆP -----")
    print("Tổng doanh thu thực tế (ĐÃ THANH TOÁN):", revenue)
    print("Tỷ lệ chiết khấu:", discount * 100, "%")
    print("Số tiền chiết khấu đại lý nhận lại:", discount_amount)



def menu(order_list):
    while True:

        print("=" * len(header))

        choice = input("""
            QUẢN LÝ ĐƠN HÀNG - AGENT ORDER

        1. Xem danh sách đơn hàng hiện có
        2. Tạo mới đơn hàng đại lý
        3. Cập nhật trạng thái thanh toán
        4. Tính tổng doanh thu & chiết khấu
        5. Thoát chương trình

        Lựa chọn của bạn: 
        """)

        if choice == "1":
            handle_display(order_list)

        elif choice == "2":
            add_order(order_list)

        elif choice == "3":
            update_status(order_list)

        elif choice == "4":
            financial_reports(order_list)

        elif choice == "5":
            print("Cảm ơn đã sử dụng chương trình!")
            break

        else:
            print("Lựa chọn không hợp lệ!")

menu(orders)