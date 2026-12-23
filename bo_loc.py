"""Bộ lọc "Sắp xếp theo" nhiều tiêu chí trên trang tìm kiếm của Tiki: xếp nhiều lượt nhờ tính ổn định của sorted."""

FIELDS = {"giá": 2, "đánh giá": 3, "đã bán": 4, "tên": 1}
ALLOWED = ("giá tăng", "giá giảm", "đánh giá giảm", "đã bán giảm", "tên tăng")


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng), đánh giá, đã bán] theo thứ tự đăng bán."""
    return [["TK01", "Tai nghe Sony", 890, 4.8, 1200], ["TK02", "Sạc dự phòng Anker", 590, 4.8, 3500],
            ["TK03", "Bình giữ nhiệt Lock&Lock", 350, 4.6, 3500], ["TK04", "Chuột Logitech", 590, 4.7, 2100],
            ["TK05", "Bàn phím Akko", 1290, 4.8, 900], ["TK06", "Đèn bàn Xiaomi", 350, 4.6, 1500]]


def parse_criteria(text):
    """Tách chuỗi tiêu chí cách nhau bằng dấu phẩy (bỏ khoảng trắng, không phân biệt hoa thường, bỏ phần rỗng).

    Trả list tiêu chí theo thứ tự ưu tiên (đầu list là tiêu chí chính). Kiểm tra theo thứ tự xuất hiện:
    tiêu chí ngoài ALLOWED, tiêu chí lặp, hai chiều của cùng một trường (mâu thuẫn); cuối cùng list rỗng.
    """
    criteria = []
    seen = []
    fields_seen = []

    parts = text.split(",")

    for part in parts:
        criterion = " ".join(part.lower().split())

        if criterion == "":
            continue

        if criterion not in ALLOWED:
            raise ValueError("Tiêu chí không hợp lệ: " + criterion)

        if criterion in seen:
            raise ValueError("Tiêu chí bị lặp: " + criterion)

        seen.append(criterion)

        field = criterion.rsplit(" ", 1)[0]

        if field in fields_seen:
            raise ValueError("Tiêu chí mâu thuẫn: " + criterion)

        fields_seen.append(field)
        criteria.append(criterion)

    if len(criteria) == 0:
        raise ValueError("Cần ít nhất một tiêu chí")

    return criteria




def sort_products(products, criteria):
    """List MỚI xếp theo criteria (list đã kiểm tra); bằng nhau ở mọi tiêu chí thì giữ thứ tự đăng bán.

    Xếp nhiều lượt bằng sorted, mỗi lượt một trường, từ tiêu chí phụ nhất tới tiêu chí chính; không sửa products.
    """
    result = products[:]

    for criterion in reversed(criteria):
        parts = criterion.rsplit(" ", 1)
        field = parts[0]
        direction = parts[1]

        index = FIELDS[field]
        reverse = direction == "giảm"

        result = sorted(
            result,
            key=lambda product: product[index],
            reverse=reverse
        )

    return result



def add_product(products, name, price_text, rating_text, sold_text):
    """Thêm sản phẩm vào cuối với mã kế tiếp (TK07, TK08, ...); trả mã."""
    name = name.strip()

    if name == "":
        raise ValueError("Tên sản phẩm không được để trống")

    price_text = price_text.strip()

    if not price_text.isdigit():
        raise ValueError("Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)")

    price = int(price_text)

    if price < 1 or price > 100000:
        raise ValueError("Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)")

    rating_text = rating_text.strip()

    if len(rating_text) != 3 or rating_text[1] != ".":
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")

    if not rating_text[0].isdigit() or not rating_text[2].isdigit():
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")

    rating = float(rating_text)

    if rating < 1.0 or rating > 5.0:
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")

    sold_text = sold_text.strip()

    if not sold_text.isdigit():
        raise ValueError("Số đã bán phải là số nguyên không âm")

    sold = int(sold_text)

    next_number = len(products) + 1
    code = "TK" + str(next_number).zfill(2)

    products.append([code, name, price, rating, sold])

    return code
