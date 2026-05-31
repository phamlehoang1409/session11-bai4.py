# Input:
# Danh sách các dictionary product_list.
# Người dùng nhập các thông tin thông qua input() bao gồm mã sản phẩm, số lượng mua, số lượng nhập.
# Output:
# Bảng thông tin tồn kho, thông báo giao dịch thành công/thất bại, báo cáo doanh thu cuối ngày

product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20, "sold": 5},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 8, "sold": 3},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 3, "sold": 7}
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for i in range(len(product_list)):
                p = product_list[i]
                status = "Còn hàng"
                if p["quantity"] == 0:
                    status = "Hết hàng"
                elif p["quantity"] <= 5:
                    status = "Sắp hết hàng"
                print(
                    f"{i + 1}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Trạng thái: {status}")

    elif choice == "2":
        pid = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        qty_input = input("Nhập số lượng khách mua: ")
        if qty_input.isdigit() and +qty_input > 0:
            qty = +qty_input
            found = False
            for p in product_list:
                if p["product_id"] == pid:
                    if p["quantity"] >= qty:
                        p["quantity"] -= qty
                        p["sold"] += qty
                        print(f"Thanh toán thành công. Tổng tiền: {qty * p['price']}")
                    else:
                        print("Số lượng trong kho không đủ để bán")
                    found = True
                    break
            if not found: print("Không tìm thấy sản phẩm cần bán")
        else:
            print("Số lượng mua không hợp lệ")

    elif choice == "3":
        pid = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        qty_input = input("Nhập số lượng nhập thêm: ")
        if qty_input.isdigit() and +qty_input > 0:
            qty = +qty_input
            found = False
            for p in product_list:
                if p["product_id"] == pid:
                    p["quantity"] += qty
                    print("Nhập hàng thành công.")
                    found = True
                    break
            if not found: print("Không tìm thấy sản phẩm cần nhập kho")
        else:
            print("Số lượng nhập không hợp lệ")

    elif choice == "4":
        total_rev = 0
        max_sold = -1
        best_product = ""

        print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
        for i in range(len(product_list)):
            p = product_list[i]
            rev = p["price"] * p["sold"]
            total_rev += rev
            print(f"{i + 1}. {p['product_name']} | Đã bán: {p['sold']} | Doanh thu: {rev}")
            if p["sold"] > max_sold:
                max_sold = p["sold"]
                best_product = p["product_name"]

        if total_rev == 0:
            print("Chưa có doanh thu phát sinh.")
        else:
            print(f"\nTổng doanh thu: {total_rev}")
            print(f"Sản phẩm bán chạy nhất: {best_product}")

    elif choice == "5":
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")