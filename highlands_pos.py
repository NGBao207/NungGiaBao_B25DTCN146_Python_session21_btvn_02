"""
Highlands Mini POS
==================
Module quản lý bán hàng CLI cho chuỗi Highlands Coffee.
Hỗ trợ: xem thực đơn, thêm món, xem giỏ, thanh toán, thoát ca.
"""

import logging

# Cấu hình Logging — chỉ in ra Terminal, không ghi file
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


# Custom Exceptions
class ItemNotFoundError(Exception):
    """Raise khi mã đồ uống không tồn tại trong thực đơn."""


class InvalidQuantityError(Exception):
    """Raise khi số lượng nhập vào <= 0."""


# Dữ liệu mặc định
DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000},
}

current_order: list = []


# Hàm nghiệp vụ (Business Logic)
def display_menu() -> None:
    """In danh sách đồ uống từ DRINK_MENU ra màn hình."""
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, info in DRINK_MENU.items():
        print(f"[{code}] - {info['name']} - {info['price']:,} VNĐ")


def add_to_order(drink_code: str, quantity_str: str) -> None:
    """
    Xác thực và thêm món vào current_order.

    Parameters
    ----------
    drink_code   : Mã đồ uống (sẽ được chuẩn hóa thành chữ hoa, bỏ khoảng trắng).
    quantity_str : Số lượng dạng chuỗi — cần chuyển sang int và kiểm tra > 0.

    Raises
    ------
    ValueError           : Khi quantity_str không chuyển được sang int.
    ItemNotFoundError    : Khi drink_code không có trong DRINK_MENU.
    InvalidQuantityError : Khi quantity <= 0.
    """
    # --- Chuẩn hóa mã đồ uống ---
    drink_code = drink_code.strip().upper()

    # --- Kiểm tra mã tồn tại ---
    if drink_code not in DRINK_MENU:
        logger.warning("ItemNotFoundError - Code: %s", drink_code)
        raise ItemNotFoundError(drink_code)

    # --- Chuyển đổi số lượng (bẫy ValueError) ---
    try:
        quantity = int(quantity_str)
    except ValueError:
        logger.error("ValueError - Invalid quantity input")
        raise

    # --- Kiểm tra số lượng > 0 ---
    if quantity <= 0:
        logger.warning("InvalidQuantityError - Quantity: %d", quantity)
        raise InvalidQuantityError(quantity)

    # --- Thêm vào giỏ ---
    current_order.append({"code": drink_code, "quantity": quantity})
    logger.info("Added %d of %s to order", quantity, drink_code)
    print(f"Đã thêm {quantity} x {DRINK_MENU[drink_code]['name']} vào giỏ hàng.")


def calculate_total(order: list) -> int:
    """
    Tính tổng tiền của một danh sách order.

    Parameters
    ----------
    order : Danh sách các dict {'code': str, 'quantity': int}.

    Returns
    -------
    int : Tổng tiền (VNĐ).
    """
    total = 0
    for item in order:
        price = DRINK_MENU[item["code"]]["price"]
        total += price * item["quantity"]
    return total


def display_order() -> None:
    """In chi tiết giỏ hàng và tổng tiền ra màn hình."""
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    header = f"{'Mã SP':<6}| {'Tên đồ uống':<22}| {'Đơn giá':<10}| {'Số lượng':<10}| Thành tiền"
    print(header)
    print("-" * 64)

    for item in current_order:
        code = item["code"]
        qty = item["quantity"]
        price = DRINK_MENU[code]["price"]
        subtotal = price * qty
        print(
            f"{code:<6}| {DRINK_MENU[code]['name']:<22}| "
            f"{price:>8,} | {qty:<10}| {subtotal:,} VNĐ"
        )

    print("-" * 64)
    total = calculate_total(current_order)
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")


def checkout() -> None:
    """Xử lý thanh toán: xác nhận, log, và làm rỗng giỏ hàng."""
    global current_order

    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    total = calculate_total(current_order)
    print("\n--- THANH TOÁN ---")
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")

    confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ").strip().lower()

    if confirm == "y":
        print("Thanh toán thành công.")
        logger.info("Checkout successful")
        current_order = []
        print("Giỏ hàng đã được làm trống.")
    elif confirm == "n":
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")


def exit_system() -> None:
    """Ghi log và kết thúc ca làm việc."""
    logger.info("Cashier logged out. System shutdown.")
    print("Đã thoát ca làm việc. Hẹn gặp lại!")


# Xử lý từng lựa chọn menu
def handle_add_to_order() -> None:
    """Đọc input và gọi add_to_order, bắt toàn bộ ngoại lệ liên quan."""
    print("\n--- THÊM MÓN VÀO GIỎ ---")
    drink_code = input("Nhập mã đồ uống: ")

    # Nếu mã không hợp lệ, dừng sớm (không hỏi số lượng)
    normalized_code = drink_code.strip().upper()
    if normalized_code not in DRINK_MENU:
        print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
        logger.warning("ItemNotFoundError - Code: %s", normalized_code)
        return

    quantity_str = input("Nhập số lượng: ")

    try:
        add_to_order(drink_code, quantity_str)
    except ValueError:
        print("Vui lòng nhập số lượng là một số nguyên!")
    except InvalidQuantityError as exc:
        print("Số lượng phải lớn hơn 0!")
        # Log đã được ghi bên trong add_to_order


def handle_choice(choice: str) -> bool:
    """
    Xử lý lựa chọn từ menu chính.

    Returns
    -------
    bool : False nếu người dùng chọn thoát, True nếu tiếp tục.
    """
    if choice == "1":
        display_menu()
    elif choice == "2":
        handle_add_to_order()
    elif choice == "3":
        display_order()
    elif choice == "4":
        checkout()
    elif choice == "5":
        exit_system()
        return False
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
    return True


# Vòng lặp chính
def run_pos() -> None:
    """Khởi chạy vòng lặp menu chính của Highlands Mini POS."""
    while True:
        print("\n========== HIGHLANDS MINI POS ==========")
        print("1. Xem thực đơn")
        print("2. Thêm món vào giỏ")
        print("3. Xem giỏ hàng & Tính tổng tiền")
        print("4. Thanh toán & Xóa giỏ hàng")
        print("5. Thoát ca làm việc")
        print("========================================")
        choice = input("Chọn chức năng (1-5): ").strip()

        should_continue = handle_choice(choice)
        if not should_continue:
            break


# Entry point
if __name__ == "__main__":
    run_pos()