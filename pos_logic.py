import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s,%(msecs)03d - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

current_order = []

def InvalidQuantityError(quantity):
    error = Exception(f"Quantity: {quantity}")
    error.type = "InvalidQuantityError"
    return error

def display_menu():
    print("--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, info in DRINK_MENU.items():
        print(f"[{code}] - {info['name']} - {info['price']:,} VNĐ")

def add_to_order(drink_code: str, quantity_str: str):
    drink_code = drink_code.strip().upper()
    
    try:
        quantity = int(quantity_str)
    except ValueError:
        logging.error("ValueError - Invalid quantity input")
        print("Vui lòng nhập số lượng là một số nguyên!")
        return

    if drink_code not in DRINK_MENU:
        print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
        logging.warning(f"ItemNotFoundError - Code: {drink_code}")
        return

    if quantity <= 0:
        print("Số lượng phải lớn hơn 0!")
        logging.warning(f"InvalidQuantityError - Quantity: {quantity}")
        raise InvalidQuantityError(quantity)

    drink_info = DRINK_MENU[drink_code]
    for item in current_order:
        if item["code"] == drink_code:
            item["quantity"] += quantity
            break
    else:
        current_order.append({
            "code": drink_code,
            "name": drink_info["name"],
            "price": drink_info["price"],
            "quantity": quantity
        })

    logging.info(f"Added {quantity} of {drink_code} to order")
    print(f"Đã thêm {quantity} x {drink_info['name']} vào giỏ hàng.")

def calculate_total() -> int:
    return sum(item["price"] * item["quantity"] for item in current_order)

def display_order() -> bool:
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return False

    print("--- GIỎ HÀNG HIỆN TẠI ---")
    print(f"{'Mã SP':<6} | {'Tên đồ uống':<18} | {'Đơn giá':<8} | {'Số lượng':<8} | Thành tiền")
    print("-" * 64)
    
    for item in current_order:
        subtotal = item["price"] * item["quantity"]
        print(f"{item['code']:<6} | {item['name']:<18} | {item['price']:,:<8} | {item['quantity']:<8} | {subtotal:,} VNĐ")
        
    print("-" * 64)
    print(f"Tổng tiền cần thanh toán: {calculate_total():,} VNĐ")
    return True

def checkout():
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    total = calculate_total()
    print("--- THANH TOÁN ---")
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")
    
    confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ").strip().lower()
    
    if confirm == 'y':
        print("Thanh toán thành công.")
        logging.info("Checkout successful")
        current_order.clear()
        print("Giỏ hàng đã được làm trống.")
    elif confirm == 'n':
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")