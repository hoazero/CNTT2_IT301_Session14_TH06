
"""Chương trình menu dòng lệnh giỏ hàng Hasaki. Chạy: python main.py"""
from gio_hang import add_item, remove_item, merge_lines, memory_report

SIZES = (1000, 10000, 100000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HASAKI - GIỎ HÀNG =====")
    print("1. Xem giỏ")
    print("2. Thêm sản phẩm")
    print("3. Bỏ sản phẩm")
    print("4. Dán nhiều dòng từ bảng tính")
    print("5. Đo bộ nhớ list, set, dict")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""

    # Khởi tạo giỏ hàng ban đầu.
    cart = {
        "SRM0101": 2,
        "TONER22": 1
    }

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                # Hiển thị giỏ theo thứ tự thêm sản phẩm.
                if cart:
                    result = ", ".join(
                        f"{sku} x{quantity}"
                        for sku, quantity in cart.items()
                    )
                    print(result)
                else:
                    print("Giỏ hàng trống.")

            case "2":
                # Thêm sản phẩm hoặc cộng số lượng.
                text = input("Sản phẩm: ")

                try:
                    sku, quantity = add_item(cart, text)
                    print(f"Giỏ có {sku} x{quantity}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                # Xóa sản phẩm khỏi giỏ.
                sku = input("SKU cần bỏ: ")

                try:
                    remove_item(cart, sku)
                    print("Đã bỏ 1 sản phẩm.")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "4":
                # Dán nhiều dòng, chỉ cập nhật khi tất cả hợp lệ.
                pasted = input("Dán các dòng sản phẩm: ")

                try:
                    count = merge_lines(cart, pasted)
                    print(
                        f"Đã gộp {count} dòng. "
                        f"Giỏ có {len(cart)} sản phẩm."
                    )
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "5":
                # Đo bộ nhớ của ba cấu trúc dữ liệu.
                rows = memory_report(SIZES)

                print("n | list (byte) | set (byte) | dict (byte)")

                for n, list_size, set_size, dict_size in rows:
                    print(
                        f"{n} | {list_size} | "
                        f"{set_size} | {dict_size}"
                    )

            case "6":
                print("Đã lưu giỏ hàng. Tạm biệt!")
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6."
                )


if __name__ == "__main__":
    main()
