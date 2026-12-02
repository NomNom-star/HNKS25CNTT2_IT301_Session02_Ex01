"""Chương trình menu dòng lệnh cho bưu cục GHTK. Chạy: python main.py"""
from don_hang import (
    make_orders,
    money,
    format_order,
    total_cod,
    find_order,
    add_order,
    count_by_district,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: in danh sách có số thứ tự và dòng tổng."""
    if not orders:
        print("Danh sách đơn đang trống.")
    else:
        # In từng đơn cùng số thứ tự trong danh sách.
        for index, order in enumerate(orders, start=1):
            print(f"{index}. {format_order(order)}")

    order_count, total_amount = total_cod(orders)
    print(f"Tổng: {order_count} đơn, thu hộ {money(total_amount)}")


def add_menu(orders):
    """Chức năng 2: hỏi dữ liệu, in kết quả hoặc thông báo lỗi."""
    code = input("Nhập mã đơn: ")
    name = input("Nhập người nhận: ")
    district = input("Nhập quận: ")
    cod_text = input("Nhập tiền thu hộ: ")

    try:
        new_order = add_order(orders, code, name, district, cod_text)
        print(f"Đã thêm đơn {new_order[0]}. Hiện có {len(orders)} đơn.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def find_menu(orders):
    """Chức năng 3: tra cứu đơn và in số mã đã so sánh."""
    code = input("Nhập mã đơn: ")
    order, comparisons = find_order(orders, code)

    if order is not None:
        print(
            f"Tìm thấy: {format_order(order)} "
            f"(đã so sánh {comparisons} mã)."
        )
    else:
        normalized_code = code.strip().upper()
        print(
            f"Không tìm thấy đơn {normalized_code} "
            f"(đã so sánh {comparisons} mã)."
        )


def district_menu(orders):
    """Chức năng 4: hỏi tên quận và in số đơn thuộc quận đó."""
    district = input("Nhập tên quận: ")
    normalized_district = district.strip()

    if not normalized_district:
        print("Lỗi: Quận không được để trống")
        return

    district_count = count_by_district(orders, normalized_district)
    print(f"Quận {normalized_district} có {district_count} đơn.")


def main():
    """Vòng lặp menu: xử lý lựa chọn 1-5 và tiếp tục khi lựa chọn không hợp lệ."""
    orders = make_orders()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_orders(orders)
        elif choice == "2":
            add_menu(orders)
        elif choice == "3":
            find_menu(orders)
        elif choice == "4":
            district_menu(orders)
        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
