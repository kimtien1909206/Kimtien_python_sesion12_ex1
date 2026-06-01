""" 
        HỆ THỐNG QUẢN LÝ GIỎ HÀNG AMAZON
INPUT:  Dữ liệu đề bài cho
    + cho dữ liệu giỏ hàng : list []
    [
        {},
        {},
        {}
    ]
    + từng sản phẩm sẽ có các thuộc tính
        + id sản phẩm
        + tên sản phẩm
        + số lượng sản phẩm
        + đơn giá 1 sản phẩm
OUTPUT: kết quả
    1. Xem chi tiết giỏ hàng
        + Xem thông tin từng sản phẩm trong giỏ hàng
    2. Thêm sản phẩm vào giỏ hàng
        + Nhập mã sản phẩm:
            TH1: mã sản phẩm đã tồn tại: thì nhập số lượng để cộng dồn
             ( kiểm tra người không đúng số, số âm)
            TH2: mã sản phẩm không tồn tại: 
                cho nhập tên, số lượng, giá, (kiểm tra số lượng, giá : thỏa mãn
                điều kiện không âm...)
    3. Cập nhật số lượng sản phẩm
        -Nhập mã sản phẩm cần cập nhật
            + Nếu đã tồn tại thì nhập số lượng mới: kiểm tra dữ liệu rồi cập nhật
            + Nếu không tồn tại thì thông báo
    4. Xóa sản phẩm trong giỏ hàng
        - Nhập mã sản phẩm cần xóa
            + Kiểm tra mã sản phẩm có tồn tại hay không
                TH1: Nếu có thì xóa: theo index hoặc giá trị
                TH2: Nếu không có thì thông báo mã sản phẩm không tồn tại
    5. Thoát chương trình

 """
cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]
while True:
    print("""
1. Xem chi tiết giỏ hàng và tính tổng tiền
2. Thêm sản phẩm
3. Cập nhật số lượng sản phẩm
4. Xóa sản phẩm
5. Thoát
""")
    choice = input("Nhập vào lựa chọn : ")
    if choice == '1':
        total = 0
        for item in cart_items:
            print(f"Tên sản phẩm: {item['name']}, số lượng: {item['number']}, giá tiền: {item['price']}")
            total += item['number'] * item['price']
        print("Tổng tiền:", total)
    elif choice == '2':
        status = False
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        for product in cart_items:
            if product_id == product['id']:
                quantity = input("Nhập vào số lượng: ")
                status = True
                if quantity.isdigit():
                    if int(quantity) > 0:
                        product["number"] += int(quantity)
                        print("Cộng dồn số lượng thành công")
                    else:
                        print("Số lượng không hợp lệ")
                else:
                    print("Số lượng không hợp lệ")
                break
        if status == False:
            product_name = input("Mời nhập tên sản phẩm: ")
            price = input("Mời nhập giá: ")
            quantity = input("Mời nhập số lượng: ")
            try:
                price = float(price)
                if price <= 0:
                    print("Giá phải lớn hơn 0")
                    continue
            except:
                print("Giá không hợp lệ")
                continue
            if not quantity.isdigit():
                print("Số lượng không hợp lệ")
                continue
            quantity = int(quantity)
            if quantity <= 0:
                print("Số lượng phải lớn hơn 0")
                continue
            new_product = {
                "id": product_id,
                "name": product_name,
                "price": price,
                "number": quantity
            }
            cart_items.append(new_product)
            print("Thêm sản phẩm thành công")
    elif choice == '3':
        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        found = False
        for product in cart_items:
            if product["id"] == product_id:
                found = True
                new_quantity = input("Nhập số lượng mới: ")
                if new_quantity.isdigit():
                    new_quantity = int(new_quantity)
                    if new_quantity > 0:
                        product["number"] = new_quantity
                        print("Cập nhật số lượng thành công")
                    else:
                        print("Số lượng phải lớn hơn 0")
                else:
                    print("Số lượng không hợp lệ")
                break
        if found == False:
            print("Mã sản phẩm không tồn tại")
    elif choice == '4':
        product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        found = False
        for product in cart_items:
            if product["id"] == product_id:
                cart_items.remove(product)
                found = True
                print("Xóa sản phẩm thành công")
                break
        if found == False:
            print("Mã sản phẩm không tồn tại")
    elif choice == '5':
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ")