
# PHÂN TÍCH VÀ THIẾT KẾ: GHÉP PHỤ KIỆN THEO NGÂN SÁCH FPT SHOP

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả đầu ra | Trường hợp đặc biệt |
|---|---|---|---|
| 1. Xem danh mục | Không có | Danh sách phụ kiện theo giá tăng dần, cuối cùng in `Có <n> phụ kiện` | Danh mục rỗng: `Có 0 phụ kiện` |
| 2. Ghép vừa đúng ngân sách | Ngân sách từ 1.000 đến 50.000.000 | `<ngân sách>: <cặp>, <s> bước` | Không tìm thấy: `<ngân sách>: không có hai món nào vừa đúng, <s> bước` |
| 3. Ghép sát ngân sách nhất | Ngân sách từ 1.000 đến 50.000.000 | `<ngân sách>: <cặp>, còn dư <số tiền>` | Không tìm thấy: `<ngân sách>: không đủ mua hai món` |
| 4. Thêm phụ kiện | Giá, mã FS và 3 chữ số, tên từ 1 đến 40 ký tự | `Đã thêm <mã> ở vị trí <i>` | Giá, mã hoặc tên sai; mã bị trùng thì in lỗi tương ứng |
| 5. Thoát | Không có | `Danh mục có <n> phụ kiện. Tạm biệt!` | Kết thúc chương trình |

### Các trường hợp đặc biệt

- Ngân sách 180.000đ: chỉ có một món 90.000đ nên không thể ghép hai món.
- Ngân sách 500.000đ: ghép được FS207 và FS209, mỗi món giá 250.000đ.
- Ngân sách nhỏ hơn tổng hai món rẻ nhất: không có cặp phù hợp.
- Danh mục rỗng hoặc chỉ có một phụ kiện: không thể ghép.
- Thêm FS208 giá 250.000đ: phải chèn giữa FS207 và FS209.
- Mã phụ kiện trùng hoặc dữ liệu không hợp lệ: không thêm vào danh mục.

## 2. Luồng chương trình

### 2.1. Các bước thực hiện

1. Khởi tạo danh mục bằng hàm `make_catalog()`.
2. Hiển thị menu gồm 5 chức năng.
3. Nhập lựa chọn từ bàn phím.
4. Xử lý lựa chọn:
   - Chọn 1: Hiển thị danh mục phụ kiện.
   - Chọn 2: Nhập ngân sách, kiểm tra hợp lệ và gọi `exact_pair()`.
   - Chọn 3: Nhập ngân sách, kiểm tra hợp lệ và gọi `closest_pair()`.
   - Chọn 4: Nhập giá, mã, tên và gọi hàm thêm phụ kiện.
   - Chọn 5: In số lượng phụ kiện và kết thúc.
5. Nếu lựa chọn hoặc dữ liệu không hợp lệ, in thông báo lỗi.
6. Tiếp tục hiển thị menu sau khi xử lý xong.
7. Kết thúc khi người dùng chọn chức năng 5.

### 2.2. Mã giả

```text
BẮT ĐẦU
    catalog = make_catalog()

    LẶP:
        Hiển thị menu
        Nhập lựa chọn

        NẾU lựa chọn = 1:
            Hiển thị danh mục

        NẾU lựa chọn = 2:
            Nhập ngân sách
            Kiểm tra ngân sách
            Nếu hợp lệ:
                Gọi exact_pair()
                Hiển thị cặp và số bước

        NẾU lựa chọn = 3:
            Nhập ngân sách
            Kiểm tra ngân sách
            Nếu hợp lệ:
                Gọi closest_pair()
                Hiển thị cặp và số tiền còn dư

        NẾU lựa chọn = 4:
            Nhập giá, mã, tên
            Kiểm tra dữ liệu
            Nếu hợp lệ:
                Chèn phụ kiện đúng vị trí
                Hiển thị vị trí được thêm

        NẾU lựa chọn = 5:
            Hiển thị số lượng phụ kiện
            Thoát vòng lặp

        NẾU lựa chọn không hợp lệ:
            Hiển thị thông báo lỗi

KẾT THÚC
```

## 3. Các bước, lưu đồ của exact_pair; chạy tay

### 3.1. Ý tưởng thuật toán

Sử dụng kỹ thuật hai con trỏ:

- `lo`: bắt đầu tại phụ kiện đầu tiên.
- `hi`: bắt đầu tại phụ kiện cuối cùng.
- Tính tổng giá của hai phụ kiện đang được trỏ tới.
- Nếu tổng bằng ngân sách, trả về cặp phụ kiện.
- Nếu tổng nhỏ hơn ngân sách, tăng `lo`.
- Nếu tổng lớn hơn ngân sách, giảm `hi`.
- Dừng khi `lo >= hi`.

Điều kiện `lo < hi` đảm bảo không ghép một phụ kiện với chính nó.

### 3.2. Các bước thực hiện

- B1: Khởi tạo `lo = 0`, `hi = len(catalog) - 1`, `steps = 0`.
- B2: Kiểm tra điều kiện `lo < hi`.
- B3: Nếu điều kiện sai, kết thúc và trả về không tìm thấy.
- B4: Tính tổng giá hai phụ kiện và tăng `steps` lên 1.
- B5: Nếu tổng bằng ngân sách, trả về cặp phụ kiện và số bước.
- B6: Nếu tổng nhỏ hơn ngân sách, tăng `lo` lên 1.
- B7: Nếu tổng lớn hơn ngân sách, giảm `hi` xuống 1.
- B8: Quay lại B2.

### 3.3. Lưu đồ thuật toán

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[lo = 0, hi = n - 1, steps = 0]
    B --> C{lo < hi?}
    C -- Không --> D[Trả về không tìm thấy]
    C -- Có --> E[Tính tổng giá và tăng steps]
    E --> F{Tổng bằng ngân sách?}
    F -- Có --> G[Trả về cặp và steps]
    F -- Không --> H{Tổng nhỏ hơn ngân sách?}
    H -- Có --> I[Tăng lo lên 1]
    H -- Không --> J[Giảm hi xuống 1]
    I --> C
    J --> C
    D --> K([Kết thúc])
    G --> K
```

### 3.4. Chạy tay ngân sách 800.000đ

Danh mục phụ kiện:

| Vị trí | Mã | Tên | Giá |
|---|---|---|---:|
| 0 | FS204 | Dán màn hình | 90.000đ |
| 1 | FS201 | Ốp lưng | 150.000đ |
| 2 | FS207 | Cáp sạc nhanh | 250.000đ |
| 3 | FS209 | Giá đỡ điện thoại | 250.000đ |
| 4 | FS203 | Củ sạc 20W | 390.000đ |
| 5 | FS206 | Chuột không dây | 490.000đ |
| 6 | FS202 | Sạc dự phòng | 650.000đ |
| 7 | FS205 | Tai nghe không dây | 890.000đ |

Ngân sách: **800.000đ**

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---:|---:|---:|---|---|
| 1 | 0 | 7 | 980.000đ | Lớn hơn | Giảm hi |
| 2 | 0 | 6 | 740.000đ | Nhỏ hơn | Tăng lo |
| 3 | 1 | 6 | 800.000đ | Bằng | Tìm thấy |

Kết quả:

```text
800.000đ: FS201 Ốp lưng (150.000đ) + FS202 Sạc dự phòng (650.000đ), 3 bước
```

### 3.5. Chạy tay ngân sách 180.000đ

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---:|---:|---:|---|---|
| 1 | 0 | 7 | 980.000đ | Lớn hơn | Giảm hi |
| 2 | 0 | 6 | 740.000đ | Lớn hơn | Giảm hi |
| 3 | 0 | 5 | 580.000đ | Lớn hơn | Giảm hi |
| 4 | 0 | 4 | 480.000đ | Lớn hơn | Giảm hi |
| 5 | 0 | 3 | 340.000đ | Lớn hơn | Giảm hi |
| 6 | 0 | 2 | 340.000đ | Lớn hơn | Giảm hi |
| 7 | 0 | 1 | 240.000đ | Lớn hơn | Giảm hi |

Sau bước 7, `lo = 0`, `hi = 0`, điều kiện `lo < hi` sai nên thuật toán dừng.

Kết quả:

```text
180.000đ: không có hai món nào vừa đúng, 7 bước
```

## 4. Vì sao bỏ được một món?

Danh mục phụ kiện phải được sắp xếp tăng dần theo giá.

Giả sử:

- `lo` là vị trí đầu tiên.
- `hi` là vị trí cuối cùng.
- Giá tại `lo` là nhỏ nhất.
- Giá tại `hi` là lớn nhất.

### Trường hợp 1: Tổng nhỏ hơn ngân sách

Nếu:

```text
price[lo] + price[hi] < budget
```

Do `price[hi]` là giá lớn nhất trong đoạn đang xét nên ghép `lo` với bất kỳ món nào khác trong đoạn cũng không thể đạt ngân sách.

Vì vậy, có thể bỏ món tại `lo` bằng cách tăng `lo`.

### Trường hợp 2: Tổng lớn hơn ngân sách

Nếu:

```text
price[lo] + price[hi] > budget
```

Do `price[lo]` là giá nhỏ nhất trong đoạn đang xét nên ghép `hi` với bất kỳ món nào khác trong đoạn cũng không thể đạt ngân sách.

Vì vậy, có thể bỏ món tại `hi` bằng cách giảm `hi`.

### Điều kiện cần thiết

Danh mục phải được sắp xếp tăng dần theo giá.

Nếu danh mục không được sắp xếp, không thể đảm bảo việc loại bỏ một đầu con trỏ sẽ không bỏ mất cặp phù hợp.

## 5. Thiết kế closest_pair; chạy tay 1.000.000đ

### 5.1. Ý tưởng thuật toán

Mục tiêu là tìm hai phụ kiện có tổng giá lớn nhất nhưng không vượt quá ngân sách.

Khởi tạo:

- `lo = 0`.
- `hi = len(catalog) - 1`.
- `best_pair = None`.
- `best_total = 0`.

Các bước thực hiện:

1. Tính tổng giá hai phụ kiện.
2. Nếu tổng không vượt ngân sách và lớn hơn `best_total`, cập nhật cặp tốt nhất.
3. Nếu tổng nhỏ hơn ngân sách, tăng `lo` để thử tăng tổng giá.
4. Nếu tổng lớn hơn ngân sách, giảm `hi` để giảm tổng giá.
5. Nếu tổng bằng ngân sách, đã tìm được kết quả tốt nhất và có thể kết thúc.
6. Dừng khi `lo >= hi`.
7. Nếu không tìm được cặp, trả về không đủ mua hai món.

### 5.2. Chạy tay ngân sách 1.000.000đ

| Bước | lo | hi | Tổng | So với ngân sách | Cập nhật kết quả | Dịch |
|---|---:|---:|---:|---|---|---|
| 1 | 0 | 7 | 980.000đ | Nhỏ hơn | Lưu 980.000đ | Tăng lo |
| 2 | 1 | 7 | 1.040.000đ | Lớn hơn | Giữ nguyên | Giảm hi |
| 3 | 1 | 6 | 800.000đ | Nhỏ hơn | Giữ 980.000đ | Tăng lo |
| 4 | 2 | 6 | 900.000đ | Nhỏ hơn | Giữ 980.000đ | Tăng lo |
| 5 | 3 | 6 | 900.000đ | Nhỏ hơn | Giữ 980.000đ | Tăng lo |
| 6 | 4 | 6 | 1.040.000đ | Lớn hơn | Giữ 980.000đ | Giảm hi |
| 7 | 4 | 5 | 880.000đ | Nhỏ hơn | Giữ 980.000đ | Tăng lo |

Sau bước 7, `lo = 5`, `hi = 5`, thuật toán kết thúc.

Kết quả tốt nhất:

```text
1.000.000đ: FS204 Dán màn hình (90.000đ) + FS205 Tai nghe không dây (890.000đ), còn dư 20.000đ
```

### 5.3. Vì sao tổng không vượt ngân sách thì dịch lo?

Khi tổng hai món nhỏ hơn ngân sách, ta có thể thử thay món ở vị trí `lo` bằng món đắt hơn để tăng tổng giá.

Nếu tổng lớn hơn ngân sách, giảm `hi` để tìm một cặp có tổng nhỏ hơn.

Nếu tổng bằng ngân sách thì đã tìm được kết quả tốt nhất, không cần tiếp tục tìm kiếm.

## 6. Big-O

Gọi `n` là số lượng phụ kiện trong danh mục.

| Thao tác | Thuật toán | Độ phức tạp thời gian | Độ phức tạp bộ nhớ phụ |
|---|---|---|---|
| Ghép vừa đúng ngân sách | Hai con trỏ | O(n) | O(1) |
| Ghép sát ngân sách nhất | Hai con trỏ | O(n) | O(1) |
| Thêm phụ kiện | Tìm vị trí và chèn vào danh sách | O(n) | O(1) |
| Xem danh mục | Duyệt danh sách | O(n) | O(1) |

### So sánh với thuật toán thử mọi cặp

**Thuật toán cũ:**

- Sử dụng hai vòng lặp lồng nhau.
- Thử lần lượt tất cả các cặp phụ kiện.
- Độ phức tạp thời gian: O(n²).

**Thuật toán mới:**

- Sử dụng hai con trỏ ở hai đầu danh sách.
- Mỗi bước loại bỏ một vị trí khỏi phạm vi tìm kiếm.
- Độ phức tạp thời gian: O(n).

Với 300.000 phụ kiện:

- Thuật toán thử mọi cặp có thể phải xét gần 45 tỷ cặp.
- Thuật toán hai con trỏ chỉ cần tối đa 299.999 lần tính tổng.

### Kết luận

Thuật toán hai con trỏ giúp giảm đáng kể thời gian tìm kiếm, tận dụng danh mục đã sắp xếp và phù hợp với yêu cầu xử lý 300.000 phụ kiện trong thời gian ngắn.
