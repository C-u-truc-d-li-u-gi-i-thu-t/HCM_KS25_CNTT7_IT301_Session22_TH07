# Phân tích và thiết kế: đếm cách dùng hết mã giảm giá Sendo

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp biên và thông báo |
|---|---|---|---|
| 1. Xem giá sản phẩm | Không có; dùng danh sách từ `make_prices()` | In danh sách giá và số sản phẩm | Danh sách rỗng vẫn in được số lượng 0 |
| 2. Chọn giải pháp | Chuỗi `1` hoặc `2` | In `Đang dùng giải pháp 1` hoặc `Đang dùng giải pháp 2` | Giá trị khác: `Lỗi: Giải pháp phải là 1 hoặc 2`; ban đầu dùng giải pháp 2 |
| 3. Đếm một mã | Chuỗi số nguyên từ 1 đến 100000 | In `Mã <giá trị>: <số cách> cách ghép` | Sai định dạng hoặc ngoài khoảng: `Lỗi: Mã giảm giá phải là số nguyên từ 1 đến 100000`; danh sách rỗng hoặc một sản phẩm cho kết quả 0 |
| 4. Đếm nhiều mã | Các mã ngăn bằng dấu `;`, ví dụ `200; 240` | In một dòng cho mỗi mã theo thứ tự nhập | Bỏ qua phần tử rỗng; nếu không có mã: `Lỗi: Chưa nhập mã giảm giá nào`; mã sai thứ k: `Lỗi: Mã thứ k: Mã giảm giá phải là số nguyên từ 1 đến 100000` |
| 5. Đo hai giải pháp | Không có; dùng các kích thước mặc định 500, 1000, 2000 | In thời gian mỗi giải pháp theo mili giây | Dữ liệu đo được tạo cố định bằng hạt giống 22 để có thể so sánh các lần chạy |
| 6. Thoát | Không có | In `Tạm biệt!` rồi kết thúc | EOF hoặc Ctrl+C cũng kết thúc gọn |
| Lựa chọn menu khác | Chuỗi bất kỳ ngoài `1` đến `6` | Không áp dụng | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` rồi tiếp tục menu |

Một cách ghép được xác định bởi hai vị trí khác nhau `i < j`, không chỉ bởi hai giá trị. Vì thế các sản phẩm có cùng giá vẫn tạo ra những cách ghép riêng.

Các bẫy chính: ba sản phẩm giá 120 cho mã 240 có 3 cặp; danh sách mẫu cho mã 200 có 7 cặp; một sản phẩm giá 50 không thể tự ghép để dùng mã 100 nên kết quả là 0; danh sách rỗng và danh sách một phần tử đều trả 0. Hai thuật toán phải cho cùng kết quả trên dữ liệu mẫu và dữ liệu có giá trùng. Với 200.000 sản phẩm, giải pháp 2 vẫn duyệt từng sản phẩm đúng một lần.

## 2. Luồng chương trình

1. Tạo danh sách giá bằng `make_prices()` và chọn `count_pairs_v2` mặc định.
2. In menu, đọc lựa chọn và thực hiện chức năng tương ứng.
3. Khi chọn giải pháp, kiểm tra lựa chọn bằng `choose()`; chỉ cập nhật giải pháp đang dùng nếu hợp lệ.
4. Khi đếm một mã, kiểm tra chuỗi bằng `check_voucher()`, rồi truyền giá trị số và danh sách vào hàm đếm đang chọn.
5. Khi đếm nhiều mã, tách theo `;`, kiểm tra lần lượt từng mã và gọi cùng hàm đếm cho mỗi mã.
6. Khi đo, gọi `benchmark()` và in ba dòng kết quả. Lựa chọn 6 kết thúc vòng lặp.

## 3. Hai giải pháp

### Giải pháp 1: thử mọi cặp

Duyệt mọi cặp chỉ số `i < j`. Nếu `prices[i] + prices[j] == voucher` thì tăng kết quả một lần. Mỗi cặp vị trí được xét đúng một lần, nên giá trùng vẫn được đếm chính xác.

Với mã 200 trên danh sách mẫu:

- Có 3 sản phẩm giá 120 và 2 sản phẩm giá 80, tạo `3 × 2 = 6` cặp.
- Sản phẩm giá 150 ghép với sản phẩm giá 50 tạo thêm 1 cặp.
- Tổng cộng có 7 cách.

Mã giả:

```text
số_cách = 0
cho i từ 0 đến n - 1:
    cho j từ i + 1 đến n - 1:
        nếu giá[i] + giá[j] bằng mã:
            số_cách += 1
trả số_cách
```

Thời gian `O(n²)`, bộ nhớ phụ `O(1)`. Cách này dễ đọc, phù hợp để đối chiếu kết quả trên danh sách nhỏ.

### Giải pháp 2: đếm bằng từ điển

Từ điển lưu `giá: số lần giá đó đã xuất hiện ở các vị trí trước`. Với mỗi giá hiện tại `x`, cần tìm `mã - x`. Số cách mới được cộng vào là số lần giá cần tìm đã xuất hiện. Sau đó mới ghi nhận giá hiện tại.

Tra trước rồi ghi sau là điều cần thiết: nếu ghi trước, một sản phẩm có thể tự ghép với chính nó khi `x * 2 == mã`. Với mã 200, mỗi sản phẩm giá 120 cộng số sản phẩm giá 80 đã gặp và ngược lại; cặp 150 + 50 được cộng khi gặp sản phẩm thứ hai trong cặp. Kết quả vẫn là 7.

Mã giả:

```text
tần_số = từ điển rỗng
số_cách = 0
với mỗi giá x trong danh sách:
    giá_cần_tìm = mã - x
    số_cách += tần_số[giá_cần_tìm] nếu có, nếu không thì cộng 0
    tăng tần_số[x] lên 1
trả số_cách
```

Thời gian trung bình `O(n)` với tra cứu từ điển, bộ nhớ phụ `O(u)` với `u` là số giá khác nhau. Hàm chỉ duyệt danh sách một lượt và không sửa danh sách đầu vào.

## 4. Chạy tay giải pháp 2 với mã 240

Danh sách giá: `120, 80, 200, 120, 150, 50, 80, 120, 170, 100`. Từ điển chỉ ghi số lần của các sản phẩm đã xét. Cột “Tổng số cách” là tổng lũy kế.

| Giá đang xét | Giá cần tìm (240 - giá) | Cộng thêm | Tổng số cách | Từ điển sau bước |
|---:|---:|---:|---:|---|
| 120 | 120 | 0 | 0 | `{120: 1}` |
| 80 | 160 | 0 | 0 | `{120: 1, 80: 1}` |
| 200 | 40 | 0 | 0 | `{120: 1, 80: 1, 200: 1}` |
| 120 | 120 | 1 | 1 | `{120: 2, 80: 1, 200: 1}` |
| 150 | 90 | 0 | 1 | `{120: 2, 80: 1, 200: 1, 150: 1}` |
| 50 | 190 | 0 | 1 | `{120: 2, 80: 1, 200: 1, 150: 1, 50: 1}` |
| 80 | 160 | 0 | 1 | `{120: 2, 80: 2, 200: 1, 150: 1, 50: 1}` |
| 120 | 120 | 2 | 3 | `{120: 3, 80: 2, 200: 1, 150: 1, 50: 1}` |
| 170 | 70 | 0 | 3 | `{120: 3, 80: 2, 200: 1, 150: 1, 50: 1, 170: 1}` |
| 100 | 140 | 0 | 3 | `{120: 3, 80: 2, 200: 1, 150: 1, 50: 1, 170: 1, 100: 1}` |

Ba sản phẩm giá 120 tạo `1 + 2 = 3` cặp vị trí. Kết quả cuối là 3.

## 5. So sánh 5 tiêu chí và số đo

Đo bằng `benchmark()` trong môi trường Python 3.12.4. Mỗi kích thước chạy một lần nên thời gian nhỏ có thể dao động nhẹ giữa các lần chạy.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 500 | 6.59 | 0.07 |
| 1000 | 24.71 | 0.10 |
| 2000 | 101.04 | 0.19 |

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | `O(n²)`; tăng nhanh khi danh sách dài | Trung bình `O(n)`; phù hợp danh sách lớn |
| Bộ nhớ | `O(1)` bộ nhớ phụ | `O(u)` cho từ điển giá đã gặp |
| Độ dễ đọc | Rất trực tiếp: thử từng cặp | Cần hiểu phần bù `mã - giá` và tần số trong từ điển |
| Dễ bảo trì | Quy tắc đơn giản, dễ dùng làm đối chiếu | Vẫn gọn; cần giữ thứ tự tra cứu trước rồi ghi nhận sau |
| Phù hợp bối cảnh | Dữ liệu nhỏ hoặc kiểm tra tính đúng | Đếm thường xuyên và gian hàng lớn, gồm 200.000 sản phẩm |

Khi `n` tăng gấp đôi từ 500 lên 1000 rồi 1000 lên 2000, thời gian giải pháp 1 tăng khoảng `3.75×` rồi `4.09×`, gần với kỳ vọng `4×` của `O(n²)`. Giải pháp 2 tăng khoảng `1.49×` rồi `1.80×`, gần `2×` của `O(n)`; phần chênh lệch đến từ chi phí cố định và nhiễu của phép đo một lần.

## 6. Lựa chọn

Chọn giải pháp 2 làm mặc định vì chức năng chính cần xử lý gian hàng lớn. Nó chỉ duyệt danh sách một lượt và số đo nhanh hơn rõ rệt trên cả ba kích thước. Giải pháp 1 vẫn được giữ để người dùng đổi sang khi cần cách đếm trực tiếp, dễ đối chiếu trên dữ liệu nhỏ.
