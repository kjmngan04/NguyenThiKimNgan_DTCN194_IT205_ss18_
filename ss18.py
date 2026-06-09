orders = [

    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},

    {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}

] 
def display_order(orders_list):
    print("--- Danh sách đơn hàng đại lý ---")
    if not orders_list:
        print("Danh sách trống!")
    print(f"{"Mã đơn":<5} | {"Tên đại lý":<20} | {"Gía trị (VND)":<5} | {"Trạng thái":<5}")
    print("-" * 60)
    for display in orders_list:
        print(f"{display['id']:<6} | {display['name']:<20} | {display['price']:<13} | {display['status']:<5}")
    
    print("-" * 60)

def check(orders_id):
    for order in orders:
        if order["id"].upper() == orders_id.upper():
            print("id bị trùng")
            return True
    return False

def add_order():
    print("TẠO MỚI ĐƠN HÀNG")
    orders_id = input('Nhập mã đơn hàng: ')
    if check(orders_id):
        return
    
    orders_name = input('Nhập tên đại lý: ')
    if orders_name == "":
        print('Tên đại lý không được để trống!')
        return
    
    orders_price = int(input('Nhập giá trị đơn hàng: '))
    if orders_price == "":
        print('Giá tiền không được để trống!')
        return
    orders.append(
    {'id': orders_id, 'name': orders_name, 'price': orders_price, 'status': 'Paid'}

    )
    print(f"[Thành công] Đơn hàng {orders_id} đã được nhập thành công")

def update_status(orders_list):
    print("=== CẬP NHẬT TRẠNG THÁI THANH TOÁN ===")
    update_id = input('Nhập mã đơn hàng cần cập nhật: ').strip()
    for i in orders_list:
        if i['id'].lower() == update_id.lower():
            if i['status'] ==  'Paid':
                print("Đơn hàng đã được thanh toán trước đó! (ERR-04)")
                return

            i['status'] = 'Paid'
            print(f'Cập nhật trạng thái đơn hàng {update_id} thành công')
            return
    print(f'Không tìm thấy đơn hàng nào có mã {update_id}')

def sum_revenue(orders_list):
    sum_tong = 0
    for i in orders_list:
        if i['status'] ==  'Paid':
           sum_tong += i['price']  

    sum_hai = 5 if sum_tong >= 100000000 else 0
    sum_ba = sum_hai * sum_tong / 100
    return sum_tong, sum_hai, sum_ba

while True:
    choice = int(input("""
QUẢN LÝ ĐƠN HÀNG - AGENT ORDER
1.Xem danh sách đơn hàng hiện có
2.Tạo mới đơn hàng đại lý
3.Cập nhật trạng thái thanh toán
4.Tính tổng doanh tu và Chiết khấu
5.Thoát chương trình
Nhập lựa chọn của bạn từ 1-5: 
"""))
    match choice:
        case 1:
            display_order(orders)
        case 2:
            add_order()
        case 3:
            update_status(orders)
        case 4:
            sum_tong, sum_hai, sum_ba = sum_revenue(orders) 
            print('----Báo cáo tài chính doanh nghiệp----')
            print(f'Tổng doanh thu thực tế đã thanh toán: {sum_tong}')
            print(f'Tỷ lệ chiết khấu áp dụng: {sum_hai}')
            print(f'Số tiền chiết khấu đại lý nhận lại: {sum_ba}')
        case 5:
            print('Thoát')
            break
        case _:
            print('Vui lòng chọn từ 1-5')

