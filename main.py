"""Chương trình menu dòng lệnh đếm cách ghép sản phẩm theo mã giảm giá Sendo. Chạy: python main.py"""
from dem_cach_ghep import make_prices, check_voucher, choose, count_many, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SENDO - ĐẾM CÁCH DÙNG HẾT MÃ GIẢM GIÁ =====")
    print("1. Xem giá sản phẩm")
    print("2. Chọn giải pháp")
    print("3. Đếm cho một mã giảm giá")
    print("4. Đếm cho nhiều mã")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    selected_solution = "2"
    selected_count = choose(selected_solution)

    while True:
        show_menu()
        try:
            menu_choice = input("Chọn chức năng (1-6): ").strip()

            if menu_choice == "1":
                price_text = ", ".join(str(price) for price in prices)
                print(f"Giá (nghìn đồng): {price_text}")
                print(f"Có {len(prices)} sản phẩm")
            elif menu_choice == "2":
                requested_solution = input("Chọn giải pháp (1 hoặc 2): ")
                selected_count = choose(requested_solution)
                selected_solution = requested_solution.strip()
                print(f"Đang dùng giải pháp {selected_solution}")
            elif menu_choice == "3":
                voucher_text = input("Mã giảm giá (nghìn đồng): ")
                voucher = check_voucher(voucher_text)
                pair_count = selected_count(prices, voucher)
                print(f"Mã {voucher}: {pair_count} cách ghép")
            elif menu_choice == "4":
                voucher_texts = input("Nhập các mã giảm giá, cách nhau bởi dấu chấm phẩy (;): ")
                results = count_many(selected_count, prices, voucher_texts)
                for voucher, pair_count in results:
                    print(f"Mã {voucher}: {pair_count} cách ghép")
            elif menu_choice == "5":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for size, first_time, second_time in benchmark():
                    print(f"n={size} | {first_time:.2f} | {second_time:.2f}")
            elif menu_choice == "6":
                print("Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            print("Tạm biệt!")
            return
        except KeyboardInterrupt:
            print("\nTạm biệt!")
            return


if __name__ == "__main__":
    main()
