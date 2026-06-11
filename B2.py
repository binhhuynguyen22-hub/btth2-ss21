import logging
import pos_logic

def main():
    while True:
        print("\n========== HIGHLANDS MINI POS ==========")
        print("1. Xem thực đơn")
        print("2. Thêm món vào giỏ")
        print("3. Xem giỏ hàng & Tính tổng tiền")
        print("4. Thanh toán & Xóa giỏ hàng")
        print("5. Thoát ca làm việc")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            pos_logic.display_menu()
        elif choice == "2":
            print("--- THÊM MÓN VÀO GIỎ ---")
            code_input = input("Nhập mã đồ uống: ")
            qty_input = input("Nhập số lượng: ")
            pos_logic.add_to_order(code_input, qty_input)
        elif choice == "3":
            pos_logic.display_order()
        elif choice == "4":
            pos_logic.checkout()
        elif choice == "5":
            logging.info("Cashier logged out. System shutdown.")
            print("Đã thoát ca làm việc. Hẹn gặp lại!")
            break
        else:
            print("Chức năng không hợp lệ, vui lòng chọn từ 1 đến 5!")

if __name__ == "__main__":
    main()