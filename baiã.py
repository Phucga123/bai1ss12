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

def view_cart():
    if len(cart_items) == 0:
        print("\nGiỏ hàng đang trống!")
        return

    total_quantity = 0
    total_amount = 0

    print("\n===== CHI TIẾT GIỎ HÀNG =====")
    print(
        f"{'ID':<10}"
        f"{'Tên sản phẩm':<30}"
        f"{'SL':<10}"
        f"{'Đơn giá':<15}"
        f"{'Thành tiền':<15}"
    )

    for item in cart_items:
        item_total = item["number"] * item["price"]

        total_quantity += item["number"]
        total_amount += item_total

        print(
            f"{item['id']:<10}"
            f"{item['name']:<30}"
            f"{item['number']:<10}"
            f"{item['price']:<15}"
            f"{item_total:<15}"
        )

    print("-" * 80)
    print(f"Tổng số lượng: {total_quantity}")
    print(f"Tổng tiền: {total_amount:,} VNĐ")


def add_product():
    product_id = input("Nhập mã sản phẩm: ").strip()
    product_name = input("Nhập tên sản phẩm: ").strip()

    try:
        quantity = int(input("Nhập số lượng: "))
        price = int(input("Nhập đơn giá: "))

        if quantity <= 0 or price < 0:
            print("Lỗi: Số lượng phải > 0 và đơn giá không được âm!")
            return

    except ValueError:
        print("Lỗi: Số lượng và đơn giá phải là số nguyên!")
        return

    for item in cart_items:
        if item["id"] == product_id:
            item["number"] += quantity
            print("Sản phẩm đã tồn tại. Đã cộng dồn số lượng.")
            return

    cart_items.append({
        "id": product_id,
        "name": product_name,
        "number": quantity,
        "price": price
    })

    print("Thêm sản phẩm thành công!")


def update_product():
    product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip()

    try:
        new_quantity = int(input("Nhập số lượng mới: "))

        if new_quantity <= 0:
            print("Lỗi: Số lượng phải lớn hơn 0!")
            return

    except ValueError:
        print("Lỗi: Số lượng phải là số nguyên!")
        return

    for item in cart_items:
        if item["id"] == product_id:
            item["number"] = new_quantity
            print("Cập nhật thành công!")
            return

    print("Mã sản phẩm không tồn tại trong giỏ hàng.")


def delete_product():
    product_id = input("Nhập mã sản phẩm cần xóa: ").strip()

    for item in cart_items:
        if item["id"] == product_id:
            cart_items.remove(item)
            print("Xóa sản phẩm thành công!")
            return

    print("Mã sản phẩm không tồn tại trong giỏ hàng.")


while True:
    print("\n===== SHOPEE CART MANAGEMENT =====")
    print("1. Xem giỏ hàng")
    print("2. Thêm sản phẩm")
    print("3. Cập nhật số lượng")
    print("4. Xóa sản phẩm")
    print("5. Thoát")

    choice = input("Nhập lựa chọn của bạn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    if choice == 1:
        view_cart()
    elif choice == 2:
        add_product()
    elif choice == 3:
        update_product()
    elif choice == 4:
        delete_product()
    elif choice == 5:
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn phải từ 1 đến 5!")