
"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""
import sys
import re


def parse_line(text):
    """(SKU in hoa, số lượng) từ chuỗi "SKU xSỐ"; SKU 4 đến 10 chữ cái hoặc chữ số, số lượng 1 đến 50."""
    original = text.strip()

    # Kiểm tra định dạng SKU x số lượng.
    match = re.fullmatch(
        r"([A-Za-z0-9]{4,10})\s+x\s*(\d+)",
        original,
        re.IGNORECASE
    )

    if match is None:
        raise ValueError(f"Dòng sản phẩm sai dạng: {original}")

    sku = match.group(1).upper()
    quantity = int(match.group(2))

    # Kiểm tra giới hạn số lượng.
    if quantity < 1 or quantity > 50:
        raise ValueError(f"Dòng sản phẩm sai dạng: {original}")

    return sku, quantity


def add_item(cart, text):
    """Thêm vào giỏ (dict SKU -> số lượng, giữ thứ tự thêm lần đầu); trả (SKU, số lượng mới)."""
    sku, quantity = parse_line(text)

    # Tra cứu SKU trong dict có độ phức tạp trung bình O(1).
    new_quantity = cart.get(sku, 0) + quantity

    if new_quantity > 50:
        raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")

    # Cập nhật khóa cũ không đổi vị trí.
    # Khóa mới tự động được thêm vào cuối dict.
    cart[sku] = new_quantity

    return sku, new_quantity


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ; trả số lượng đã bỏ."""
    sku = sku_text.strip().upper()

    if sku not in cart:
        raise ValueError(f"Giỏ không có {sku}")

    return cart.pop(sku)


def merge_lines(cart, pasted):
    """Gộp nhiều dòng cách nhau dấu chấm phẩy vào giỏ; kiểm tra hết trước khi thêm (lỗi thì giỏ không đổi). Trả số dòng."""
    lines = pasted.split(";")

    # Tạo bản sao để đảm bảo tính nguyên tử.
    temp_cart = cart.copy()

    for line in lines:
        sku, quantity = parse_line(line)

        new_quantity = temp_cart.get(sku, 0) + quantity

        if new_quantity > 50:
            raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")

        temp_cart[sku] = new_quantity

    # Chỉ cập nhật giỏ thật sau khi tất cả dòng hợp lệ.
    cart.clear()
    cart.update(temp_cart)

    return len(lines)


def memory_report(sizes):
    """Mỗi n: (n, byte list, byte set, byte dict) của riêng vùng chứa với n SKU khác nhau (sys.getsizeof)."""
    results = []

    for n in sizes:
        # Tạo n SKU khác nhau.
        skus = [f"HS{i:06d}" for i in range(n)]

        # Chuyển sang set và dict.
        sku_set = set(skus)
        sku_dict = dict.fromkeys(skus, 1)

        # Đo riêng vùng chứa, không tính kích thước chuỗi.
        list_size = sys.getsizeof(skus)
        set_size = sys.getsizeof(sku_set)
        dict_size = sys.getsizeof(sku_dict)

        results.append((
            n,
            list_size,
            set_size,
            dict_size
        ))

    return results
