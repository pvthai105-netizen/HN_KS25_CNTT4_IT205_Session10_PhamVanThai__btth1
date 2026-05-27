# logic chương trình đầu tiên khởi tạo list chứa các sản phẩm trong giỏ hàng theo format [MÃ_SẢN_PHẨM, TÊN_SẢN_PHẨM, SỐ_LƯỢNG, ĐƠN_GIÁ]
# triển khai vòng lặp while True để liên tục hiển thị menu chính cho người dùng nhập lựa chọn
# kiểm tra dữ liệu nhập vào nếu rỗng hoặc sai lựa chọn thì thông báo lỗi và cho nhập lại
# chức năng 1 dùng for kết hợp enumerate để hiển thị toàn bộ sản phẩm trong giỏ hàng theo dạng bảng
# mỗi dòng sẽ hiển thị STT mã sản phẩm tên sản phẩm số lượng đơn giá và thành tiền
# đơn giá và thành tiền được format bằng dấu phẩy phân cách hàng nghìn và thêm ký tự đ phía sau
# nếu giỏ hàng rỗng thì thông báo chưa có sản phẩm trong giỏ hàng
# chức năng 2 dùng để thêm sản phẩm mới hoặc cộng dồn số lượng nếu sản phẩm đã tồn tại
# đầu tiên cho người dùng nhập mã sản phẩm tên sản phẩm số lượng và đơn giá
# dùng strip và upper để chuẩn hóa dữ liệu mã sản phẩm
# kiểm tra số lượng và đơn giá có phải số hay không bằng isdigit
# sau đó ép kiểu về int rồi kiểm tra phải lớn hơn 0
# triển khai biến found = False để biểu thị trạng thái chưa tìm thấy sản phẩm
# duyệt từng sản phẩm trong cart_items nếu mã sản phẩm đã tồn tại thì cộng dồn số lượng và cập nhật found = True
# nếu sau khi duyệt xong mà found vẫn bằng False thì append sản phẩm mới vào list
# chức năng 3 dùng để cập nhật số lượng sản phẩm theo mã sản phẩm
# cho người dùng nhập mã sản phẩm cần cập nhật sau đó duyệt list để tìm sản phẩm tương ứng
# nếu tìm thấy thì tiếp tục nhập số lượng mới
# kiểm tra dữ liệu nhập vào có hợp lệ hay không bằng isdigit sau đó ép kiểu int và kiểm tra lớn hơn 0
# sau đó cập nhật lại số lượng qua index cart[2]
# nếu duyệt hết list mà không tìm thấy thì thông báo sản phẩm không tồn tại
# chức năng 4 dùng để xóa sản phẩm khỏi giỏ hàng theo mã sản phẩm
# cho người dùng nhập mã sản phẩm cần xóa sau đó duyệt list để tìm sản phẩm tương ứng
# nếu tìm thấy thì dùng remove(cart) để xóa sản phẩm khỏi list rồi thông báo xóa thành công
# nếu duyệt hết mà không tìm thấy thì thông báo sản phẩm không tồn tại
# chức năng 5 dùng để thoát chương trình bằng break


cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    choose = input("""===============================================
        SHOPEE CART MANAGEMENT SYSTEM
===============================================
1. Xem chi tiêt giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn sô lượng
3. Cập nhật sô lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
===============================================
Mời bạn chọn chức năng (1-5): """).strip()
    match choose:
        case "1":
            print('--- CHI TIẾT GIỎ HÀNG ---')
            print('-'*77)
            print(f'{'STT'} | {'Mã SP':<2} | {'TÊN SẢN PHẨM':<20} | {'SL':<2} | {'Đơn Giá':<15} | {'Thành Tiền':<15} |')
            for i, cart in enumerate(cart_items):
                price = f'{cart[3]:,}đ'
                money = f'{cart[3] * cart[2]:,}đ'
                print(f'{i+1:<3} | {cart[0]:<2}  | {cart[1]:<20} | {cart[2]:<2} | {price:<15} | {money:<15} |')
            print('-'*77) 
        case "2":
            product_id = input("Mã sản phẩn: ").strip().upper()
            product_name = input("Tên sản phẩm: ").strip()
            while True:
                quantity = input("Số lượng: ").strip()
                price = input("Đơn giá: ").strip()
                if not quantity.isdigit() or not price.isdigit():
                    print("Vui lòng nhập số hợp lệ!")
                    continue
                quantity = int(quantity)
                price = int(price)
                if quantity <= 0 or price <= 0:
                    print("Số lượng và đơn giá phải lớn hơn 0!")
                    continue

                found = False
                for cart in cart_items:
                    if cart[0] == product_id:
                       cart[2]+=quantity
                       found = True
                       print("Đã cộng dồn só lượng sản phẩm")
                       break
                if not found:
                    cart_items.append([product_id, product_name, quantity, price])
                    print("Đã thêm sản phẩm mới.")
                break
        case "3":
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            found = False
            for cart in cart_items:
                if cart[0] == product_id:
                    while True:
                        quantity = input("Nhập số lượng thay đổi: ").strip()
                        if not quantity.isdigit():
                            print("Vui lòng nhập đúng định dạng")
                            continue
                        quantity = int(quantity)
                        if quantity <= 0:
                            print("Vui lòng nhập số lượng lớn hơn 0")
                            continue
                       
                        cart[2] = quantity
                        found = True
                        print("Đã cập nhật số lượng")
                        break
                    break
            if not found:
                    print("Mã sản phẩm không tồn tại trong giỏ hàng.")
        case "4":
            product_id = input("Nhập vào mã sản phẩm cần xóa:").strip().upper()
            found = False
            for cart in cart_items:
                if cart[0] == product_id:
                    cart_items.remove(cart)
                    found = True
                    print("Đã xóa sản phẩm")
                    break
            if not found:
                print("Sản phẩm không tồn tại!")
        case "5":
            print("Thoát chương trình!")
            break
        case _:
            print("Không có lựa chọn này")