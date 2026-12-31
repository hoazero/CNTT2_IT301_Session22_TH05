
"""Ghép hai phụ kiện theo ngân sách của FPT Shop: danh mục luôn xếp tăng dần theo (giá, mã)."""


def make_catalog():
    """Có sẵn. Danh mục phụ kiện: list (giá, mã, tên) ĐÃ xếp tăng dần theo (giá, mã)."""
    return [(90000, "FS204", "Dán màn hình"), (150000, "FS201", "Ốp lưng"), (250000, "FS207", "Cáp sạc nhanh"),
            (250000, "FS209", "Giá đỡ điện thoại"), (390000, "FS203", "Củ sạc 20W"), (490000, "FS206", "Chuột không dây"),
            (650000, "FS202", "Sạc dự phòng"), (890000, "FS205", "Tai nghe không dây")]


def money(value):
    """Có sẵn. 890000 -> '890.000đ'."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_amount(text):
    """Có sẵn. Số tiền là số nguyên từ 1000 đến 50000000, cho phép dấu chấm ngăn cách; trả int."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or not 1000 <= int(t) <= 50000000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 đến 50000000")
    return int(t)


def exact_pair(catalog, budget):
    """Hai phụ kiện khác nhau có tổng giá đúng bằng budget, tìm bằng hai con trỏ."""
    lo = 0
    hi = len(catalog) - 1
    steps = 0

    while lo < hi:
        total = catalog[lo][0] + catalog[hi][0]
        steps += 1

        if total == budget:
            return (catalog[lo], catalog[hi]), steps

        if total < budget:
            lo += 1
        else:
            hi -= 1

    return None, steps


def closest_pair(catalog, budget):
    """Tìm cặp có tổng lớn nhất không vượt budget; nếu bằng nhau giữ cặp gặp trước."""
    lo = 0
    hi = len(catalog) - 1
    best_pair = None
    best_total = -1

    while lo < hi:
        total = catalog[lo][0] + catalog[hi][0]

        if total <= budget:
            if total > best_total:
                best_total = total
                best_pair = (catalog[lo], catalog[hi])

            if total == budget:
                return best_pair

            lo += 1
        else:
            hi -= 1

    return best_pair


def add_item(catalog, codes, price_text, code, name):
    """Thêm phụ kiện đúng vị trí theo giá và mã; trả về phụ kiện và vị trí từ 0."""
    price = check_amount(price_text)

    code = str(code).strip().upper()
    name = str(name).strip()

    if (
        len(code) != 5
        or code[:2] != "FS"
        or not code[2:].isdigit()
    ):
        raise ValueError("Mã phụ kiện phải có dạng FS và 3 chữ số")

    if code in codes:
        raise ValueError(f"Mã phụ kiện đã có: {code}")

    if not 1 <= len(name) <= 40:
        raise ValueError("Tên phụ kiện phải có từ 1 đến 40 ký tự")

    new_item = (price, code, name)

    # Tìm vị trí chèn bằng tìm kiếm nhị phân.
    lo = 0
    hi = len(catalog)

    while lo < hi:
        mid = (lo + hi) // 2

        if catalog[mid][:2] < new_item[:2]:
            lo = mid + 1
        else:
            hi = mid

    # Chèn phụ kiện và cập nhật tập mã.
    catalog.insert(lo, new_item)
    codes.add(code)

    return new_item, lo
