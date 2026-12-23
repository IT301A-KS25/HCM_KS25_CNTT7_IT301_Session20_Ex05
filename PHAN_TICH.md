# Phân tích và thiết kế: bộ lọc sắp xếp Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem sản phẩm | Không có | Danh sách theo thứ tự đăng bán | Không có |
| Sắp xếp | Chuỗi tiêu chí (str) | Danh sách mới theo thứ tự ưu tiên | Tiêu chí không hợp lệ, bị lặp, mâu thuẫn hoặc cần ít nhất một tiêu chí |
| Đăng bán | Tên, giá, đánh giá, số đã bán (str) | Thêm sản phẩm, sinh mã TK07, TK08,... | Tên sản phẩm không được để trống; Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng); Đánh giá phải có dạng X.Y từ 1.0 đến 5.0; Số đã bán phải là số nguyên không âm |
| Thoát | Lựa chọn (str) | In lời chào tạm biệt và kết thúc | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình
Khởi tạo danh sách sản phẩm bằng make_products().
Hiển thị menu và nhận lựa chọn.
Dùng match case để xử lý:
1: Hiển thị sản phẩm theo thứ tự đăng bán.
2: Nhập tiêu chí, gọi parse_criteria() kiểm tra, gọi sort_products() và in kết quả.
3: Nhập thông tin, gọi add_product() kiểm tra và thêm sản phẩm.
4: Thoát chương trình
Trường hợp khác: In thông báo lỗi.
Nếu dữ liệu sai, bắt ValueError, in lỗi và quay lại menu.

## 3. Xếp nhiều lượt và tính ổn định: chạy tay
Lượt 1: Đánh giá giảm
TK01 → TK02 → TK05 → TK04 → TK03 → TK06

Lượt 2: Giá tăng
TK03 → TK06 → TK02 → TK04 → TK01 → TK05

Kết quả cuối cùng:
| Thứ tự | Mã | Giá | Đánh giá |
|---|---|---|---|
| 1 | TK03 | 350 | 4.6 |
| 2 | TK06 | 350 | 4.6 |
| 3 | TK02 | 590 | 4.8 |
| 4 | TK04 | 590 | 4.7 |
| 5 | TK01 | 890 | 4.8 |
| 6 | TK05 | 1290 | 4.8 |

## 4. So với khóa tuple; Big-O
Khóa tuple: Có thể dùng một lần sorted() nếu xây dựng được khóa kết hợp cho tất cả tiêu chí.
Nhiều lượt sorted(): Phù hợp khi số tổ hợp tiêu chí linh hoạt, không cần viết sẵn khóa cho từng tổ hợp.
Ưu điểm: Dễ mở rộng, mỗi tiêu chí được xử lý riêng và tận dụng tính ổn định của sorted().

Độ phức tạp:
Với n sản phẩm, một lượt sắp xếp: O(n log n).
Với c tiêu chí: O(c × n log n).
Bộ nhớ phụ: O(n) cho danh sách kết quả mỗi lượt.

## 5. Lưu đồ đọc chuỗi tiêu chí
       BẮT ĐẦU
           |
     Nhận chuỗi text
           |
    Tách theo dấu phẩy
           |
    Chuẩn hóa từng phần
 (lower + strip khoảng trắng)
           |
      Còn phần tử?
       /       \
     Có         Không
      |           |
  Phần tử rỗng?  Danh sách rỗng?
    /    \         /    \
  Có     Không    Có    Không
   |       |       |      |
 Bỏ qua  Hợp lệ?  Báo lỗi  Trả kết quả
           |
        /     \
      Không    Có
        |       |
    Báo lỗi   Đã lặp?
               /   \
             Có    Không
              |      |
           Báo lỗi  Mâu thuẫn?
                    /    \
                  Có     Không
                   |       |
                Báo lỗi  Thêm tiêu chí
                           |
                       Phần tiếp theo

Thứ tự kiểm tra lỗi: Tiêu chí không hợp lệ → Tiêu chí bị lặp → Tiêu chí mâu thuẫn → Danh sách rỗng.
