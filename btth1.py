import logging


# hàm hiển thị
def view_menu(drink_menu):
    if not drink_menu:
        print("Không có món !!")
        return

    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, item in drink_menu.items():
        print(f"[{code}] - {item['name']} - {item['price']:,} VNĐ")


# Hàm thêm món
def add_to_order(current_order, drink_menu):
    print("\n--- THÊM MÓN VÀO GIỎ ---")

    try:
        drink_code = input("Nhập mã đồ uống: ").strip().upper()

        if drink_code not in drink_menu:
            print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")

            logging.warning(f"ItemNotFoundError - Code: {drink_code}")

        quantity = int(input("Nhập số lượng: "))

        if quantity <= 0:
            print("Số lượng phải lớn hơn 0!")

            logging.warning(f"InvalidQuantityError - Quantity: {quantity}")

        current_order.append({"code": drink_code, "quantity": quantity})

        logging.info(f"Added {quantity} of {drink_code} to order")

        print(
            f"Đã thêm {quantity} x " f"{drink_menu[drink_code]['name']} vào giỏ hàng."
        )

    except ValueError:
        print("Vui lòng nhập số lượng là một số nguyên!")
        logging.error("ValueError - Invalid quantity input")


# Hàm tính tổng
def calculate_total(current_order, drink_menu):
    total = 0

    for item in current_order:
        total += drink_menu[item["code"]]["price"] * item["quantity"]

    return total


# Hàm hiển thị và tổng
def view_order(current_order, drink_menu):
    if len(current_order) == 0:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print("Mã SP | Tên đồ uống | Đơn giá | Số lượng | Thành tiền")

    print("-" * 65)

    for item in current_order:
        code = item["code"]
        quantity = item["quantity"]

        name = drink_menu[code]["name"]
        price = drink_menu[code]["price"]

        subtotal = price * quantity

        print(f"{code} | {name} | " f"{price:,} | {quantity} | " f"{subtotal:,} VNĐ")

    print("-" * 65)

    total = calculate_total(current_order, drink_menu)

    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")


# Thanh toán


def checkout(current_order, drink_menu):
    if len(current_order) == 0:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    total = calculate_total(current_order, drink_menu)

    print("\n--- THANH TOÁN ---")
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")

    confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ").strip().lower()

    if confirm == "y":
        print("Thanh toán thành công.")

        logging.info("Checkout successful")

        current_order.clear()

        print("Giỏ hàng đã được làm trống.")

    elif confirm == "n":
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")

    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")


def main():

    logging.basicConfig(
        filename="./ss21/logging_btth1.log",
        format="%(asctime)s - %(levelname)s - %(message)s.",
        level=logging.INFO,
        encoding="utf-8",
    )

    current_order = []

    drink_menu = {
        "P1": {"name": "Phin Sữa Đá", "price": 35000},
        "F1": {"name": "Freeze Trà Xanh", "price": 55000},
        "T1": {"name": "Trà Sen Vàng", "price": 45000},
    }

    while True:
        choice = input("""\n========== HIGHLANDS MINI POS ==========
1. Xem thực đơn
2. Thêm món vào giỏ
3. Xem giỏ hàng & Tính tổng tiền
4. Thanh toán & Xóa giỏ hàng
5. Thoát ca làm việc
========================================
Chọn chức năng (1-5):_""")

        if choice.strip() == "":
            print("   Không được để trống")
            continue
        try:
            choice = int(choice)
        except ValueError:
            print("    Vui lòng nhập số nguyên")
            continue

        match choice:
            case 1:
                view_menu(drink_menu)
            case 2:
                add_to_order(current_order, drink_menu)
            case 3:
                view_order(current_order, drink_menu)
            case 4:
                checkout(current_order, drink_menu)
            case 5:
                logging.info("Cashier logged out. System shutdown.")

                print("Đã thoát ca làm việc. Hẹn gặp lại!")

                break
            case _:
                print("Vui lòng nhập lựa chọn từ 1 đến 5")
                continue


if __name__ == "__main__":
    main()
