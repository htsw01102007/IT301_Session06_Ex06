# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (Thêm giá phiên mới) | `raw: str` -> `price: int` | `"Đã thêm phiên <n>."` (thêm vào cuối danh sách) | Ngoài `1.000..10.000.000`, số thực, chữ, âm, rỗng: `"Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000"`. |
| 2 (Xem k phiên gần nhất) | `k_text: str` -> `k: int > 0` | Dòng `k` giá gần nhất theo thứ tự phiên và `"Trung bình <m> phiên: <giá>"` (làm tròn xuống) | `k <= 0`, chữ, số thực: `"Lỗi: Số phiên phải là số nguyên dương"`. `k >` tổng số phiên: tự động lấy toàn bộ các phiên hiện có. |
| 3 (Mua bán tốt nhất) | Chọn `"3"` từ menu chính | `"Mua phiên <a>, bán phiên <b>: lãi <tiền> mỗi cổ phiếu."` (`a < b`, đánh số từ 1) | Dãy rỗng, 1 phiên, hoặc giá giảm dần (không có lãi `> 0`): `"Không có cách mua bán nào có lãi."`. Cùng lãi: ưu tiên bán sớm nhất, rồi mua sớm nhất. |
| 4 (Đo hiệu năng) | Chọn `"4"` từ menu chính | Bảng `n \| best_trade (ms) \| getsizeof list giá (byte)` với `n = 50000, 100000, 200000` | Không có dữ liệu nhập từ người dùng. |
| 5 & Menu chính | Lựa chọn `str` | Chọn `"5"`: `"Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!"` | Nhập khác `1..5`: `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."` |

## 2. Luồng chương trình

```text
Khởi tạo prices = make_prices()
Lặp vô hạn:
    In menu chính (1..5), đọc choice
    Nếu choice == "1": đọc giá -> gọi add_price() trong try/except ValueError -> in số thứ tự phiên mới hoặc "Lỗi: ..."
    Nếu choice == "2": đọc k -> kiểm tra k > 0 -> gọi recent_average(prices, k) -> in dãy giá và trung bình làm tròn xuống
    Nếu choice == "3": gọi best_trade(prices) (duyệt 1 lượt) -> in cặp phiên mua/bán tốt nhất hoặc báo không có lãi
    Nếu choice == "4": gọi benchmark((50000, 100000, 200000)) -> in bảng thời gian & dung lượng list
    Nếu choice == "5": in lưu ý học tập -> kết thúc
    Ngược lại: báo lựa chọn không hợp lệ (1-5)
```

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp `(mua, bán)` | `1 + 2 + ... + (n - 1) = n(n - 1) / 2` cặp | `O(n²)` | ~`1,25 × 10¹¹` cặp (mất khoảng **1,5 – 2 giờ** trên Python, không thể phản hồi) |
| Một lượt duyệt (`best_trade`) | `2(n - 1)` phép so sánh (1 cho lãi tốt nhất, 1 cho đáy mới ở mỗi phiên) | `O(n)` thời gian, `O(1)` bộ nhớ phụ | ~`10⁶` phép so sánh (**~0,07 giây**, hoàn tất tức thời dưới 1 giây) |

Chạy tay trên 10 phiên mẫu (`[97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]`):

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | `97.500đ` | Phiên 1 (`97.500đ`) | Chưa có (`None`) |
| 2 | `98.200đ` | Phiên 1 (`97.500đ`) | Mua 1, bán 2: lãi `700đ` |
| 3 | `96.800đ` | Phiên 3 (`96.800đ`) | Mua 1, bán 2: lãi `700đ` |
| 4 | `95.400đ` | Phiên 4 (`95.400đ`) | Mua 1, bán 2: lãi `700đ` |
| 5 | `99.100đ` | Phiên 4 (`95.400đ`) | Mua 4, bán 5: lãi `3.700đ` |
| 6 | `101.300đ` | Phiên 4 (`95.400đ`) | Mua 4, bán 6: lãi `5.900đ` |
| 7 | `100.200đ` | Phiên 4 (`95.400đ`) | Mua 4, bán 6: lãi `5.900đ` |
| 8 | `102.800đ` | Phiên 4 (`95.400đ`) | Mua 4, bán 8: lãi `7.400đ` |
| 9 | `101.900đ` | Phiên 4 (`95.400đ`) | Mua 4, bán 8: lãi `7.400đ` |
| 10 | `103.500đ` | Phiên 4 (`95.400đ`) | **Mua 4, bán 10: lãi `8.100đ`** |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.13, Windows 11 (CPU Intel64)

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | `6.36` | `444376` |
| 100.000 | `13.20 (x2.1)` | `800984` |
| 200.000 | `28.57 (x2.2)` | `1624056` |

Nhận xét:
- Khi `n` tăng gấp đôi, cả thời gian chạy `best_trade` lẫn `sys.getsizeof(prices)` đều tăng **xấp xỉ 2 lần**, phản ánh đúng độ phức tạp tuyến tính `O(n)`.
- `sys.getsizeof` của list giá **không** tính bộ nhớ của các đối tượng số nguyên `int` bên trong (~28 byte mỗi số): nó chỉ đo vùng nhớ của riêng khung `list` (mảng chứa các con trỏ 8 byte trỏ tới từng số + phần đệm cấp phát dư của CPython).
