"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục Giao Hàng Tiết Kiệm (GHTK).

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    order_count = len(orders)
    total_amount = 0

    # Cộng tiền thu hộ của từng đơn.
    for order in orders:
        total_amount += order[3]

    return order_count, total_amount


def find_order(orders, code):
    """Tìm đơn theo mã (không phân biệt hoa thường, bỏ khoảng trắng hai đầu).
    Trả về bộ (đơn tìm thấy hoặc None, số lần so sánh mã).
    """
    search_code = str(code).strip().upper()
    comparisons = 0

    # Tìm tuần tự từ đầu danh sách và dừng ngay khi gặp mã cần tìm.
    for order in orders:
        comparisons += 1
        if order[0].strip().upper() == search_code:
            return order, comparisons

    return None, comparisons


def add_order(orders, code, name, district, cod_text):
    """Thêm đơn vào cuối danh sách và trả về đơn mới.

    Dữ liệu sai báo ValueError với thông báo được quy định; danh sách giữ nguyên.
    """
    new_code = str(code).strip().upper()
    new_name = str(name).strip()
    new_district = str(district).strip()

    # Kiểm tra mã đơn trước các trường còn lại.
    if not new_code:
        raise ValueError("Mã đơn không được để trống")

    # Không cho phép thêm mã đã tồn tại, kể cả khi khác chữ hoa/chữ thường.
    for order in orders:
        if order[0].strip().upper() == new_code:
            raise ValueError(f"Mã đơn {new_code} đã tồn tại")

    if not new_name:
        raise ValueError("Người nhận không được để trống")

    if not new_district:
        raise ValueError("Quận không được để trống")

    # Chỉ chấp nhận giá trị chuyển được thành số nguyên và không âm.
    try:
        cod_amount = int(str(cod_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    if cod_amount < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    # Chỉ thêm sau khi mọi dữ liệu đã hợp lệ để tránh thay đổi danh sách khi lỗi.
    new_order = [new_code, new_name, new_district, cod_amount]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    """Số đơn của một quận (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    search_district = str(district).strip().casefold()
    district_count = 0

    for order in orders:
        if order[2].strip().casefold() == search_district:
            district_count += 1

    return district_count
