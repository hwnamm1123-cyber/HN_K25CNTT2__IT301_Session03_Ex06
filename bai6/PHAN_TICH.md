# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

| Chức năng | Dữ liệu nhập  | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | - Cách xem: `str` (`"1"` hoặc `"2"`).<br>- Nếu chọn `"2"`: số lượng `k` (`str` chuyển sang `int > 0`). | - Cách 1: Toàn bộ giao dịch từ cũ đến mới dạng `<mã> \| <loại> \| <số tiền> \| số dư <tiền>`.<br>- Cách 2: `k` giao dịch gần nhất (mới nhất trước) dạng `<mã> \| <loại> \| <số tiền>`. | - Nhập `k <= 0`, số thập phân hoặc chữ: `Lỗi: Số giao dịch phải là số nguyên dương.` |
| 2 | - Loại giao dịch: `str` (`"THU"` / `"CHI"`, không phân biệt hoa thường).<br>- Số tiền: `str` chuyển sang `int > 0`. | - Thêm giao dịch mới với mã tự tăng (`GD007`, ...) và in: `Đã ghi <mã>. Số dư: <tiền>`. | - Loại khác `THU`/`CHI` hoặc số tiền `<= 0`, thập phân, chữ: thông báo lỗi chuẩn theo docstring của `add_tx`.<br>- `CHI` vượt quá số dư hiện tại: `Lỗi: Không đủ tiền trong quỹ: số dư <tiền>` (giữ nguyên sổ). |
| 3 (2 báo cáo) | - Cách báo cáo: `str` (`"1"` hoặc `"2"`). | - Cách 1: Tổng thu, tổng chi và số dư hiện tại.<br>- Cách 2: Tối đa 3 khoản `CHI` lớn nhất (nếu bằng nhau giữ thứ tự xuất hiện trong sổ). | - Cách 2 khi sổ chưa có giao dịch `CHI` nào: `Chưa có khoản chi nào.` |
| 4 | - Không cần nhập thêm tham số từ bàn phím. | - Bảng đo thời gian tính số dư (`ms`) và bộ nhớ `sys.getsizeof` (`byte`) của list sổ ứng với `n = 20.000`, `40.000`, `80.000`. | - Không có bẫy nhập liệu. |
| Menu chính, menu phụ | - Lựa chọn menu: `str` (`"1"`–`"5"` ở menu chính; `"1"`–`"2"` ở menu phụ). | - Chuyển đến chức năng tương ứng; chọn `"5"` in `Chốt ca với số dư <tiền>. Tạm biệt!` và thoát vòng lặp. | - Menu chính nhập sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`<br>- Menu phụ nhập sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. **Khởi tạo:** Nạp quỹ đầu ca `OPENING = 2_000_000` và danh sách giao dịch mẫu từ `make_book()`
2. **Vòng lặp chính (`while True`):**
   - In menu chính (5 lựa chọn). Đọc chuỗi lựa chọn từ người dùng (`.strip()`)
   - **Nhánh 1 (Xem sổ quỹ):** Đọc lựa chọn menu phụ:
     - `"1"`: Gọi hàm tính danh sách kèm số dư lũy tiến trong một lượt duyệt và in từng dòng
     - `"2"`: Đọc `k`, kiểm tra số nguyên dương (`isdigit()` và `int(k) > 0`), gọi hàm lấy `k` giao dịch cuối theo thứ tự đảo ngược và in ra
     - Khác `"1"`, `"2"`: In `Lựa chọn không hợp lệ.`
   - **Nhánh 2 (Ghi giao dịch):**
     - Đọc loại giao dịch và chuỗi số tiền
     - Gọi hàm nghiệp vụ `add_tx(...)` để kiểm tra tính hợp lệ (loại `THU`/`CHI`, số tiền nguyên dương, kiểm tra số dư nếu là `CHI`)
     - Nếu hợp lệ: cập nhật sổ và in `Đã ghi <mã>. Số dư: <tiền>`. Nếu lỗi: bắt ngoại lệ / nhận thông báo lỗi và in ra mà không làm dừng chương trình
   - **Nhánh 3 (Báo cáo):** Đọc lựa chọn menu phụ:
     - `"1"`: Tính tổng thu, tổng chi, số dư cuối và in báo cáo
     - `"2"`: Lọc các giao dịch `"CHI"`, sắp xếp giảm dần theo số tiền (Python `sort`/`sorted` dùng Timsort có tính ổn định nên tự giữ nguyên thứ tự gốc khi bằng nhau), lấy 3 phần tử đầu; nếu rỗng in `Chưa có khoản chi nào.`
     - Khác `"1"`, `"2"`: In `Lựa chọn không hợp lệ.`
   - **Nhánh 4 (Đo hiệu năng):** Gọi `benchmark()` chạy trên `make_big_book(n)` với `n = 20.000, 40.000, 80.000` và in bảng kết quả
   - **Nhánh 5 (Thoát):** Tính số dư hiện tại, in `Chốt ca với số dư <tiền>. Tạm biệt!` và `break`
   - **Lựa chọn khác:** In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 3. Hai cách tính số dư từng dòng

| Cách | Số phép cộng với n giao dịch | Big-O | Ước tính với 40.000 |
|---|---|---|---|
| Cộng lại từ đầu cho mỗi dòng | $1 + 2 + \dots + n = \frac{n(n+1)}{2}$ | $O(n^2)$ | $\approx 800.000.000$ phép tính ($\approx 25 - 60\text{ giây}$ bằng Python thuần, gây đứng màn hình) |
| Một lượt duyệt | $n$ (mỗi giao dịch cộng/trừ dồn 1 lần vào biến `balance`) | $O(n)$ | $40.000$ phép tính ($\approx 1,5 - 3\text{ ms}$, nhanh hơn hàng chục nghìn lần) |

## 4. Số đo trên máy của bạn


| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---|---|---|
| 20.000 | *(điền số đo)* | *(điền số đo)* |
| 40.000 | *(điền số đo)* | *(điền số đo)* |
| 80.000 | *(điền số đo)* | *(điền số đo)* |

Nhận xét:
- **Thời gian thực thi:** Khi `n` tăng gấp đôi (`20.000 -> 40.000 -> 80.000`), thời gian tính số dư tăng xấp xỉ **2 lần** (`x2.0`), chứng minh thuật toán có độ phức tạp tuyến tính $O(n)$
- **Bộ nhớ `sys.getsizeof`:** Khi `n` tăng gấp đôi, dung lượng `getsizeof(book)` cũng tăng xấp xỉ **2 lần** (do mảng con trỏ bên trong `list` của Python cấp phát theo cấp số nhân để chứa `n` tham chiếu, mỗi tham chiếu 8 byte trên hệ điều hành 64-bit)
- **`getsizeof` có tính các list con không?** **Không.** Hàm `sys.getsizeof(list_obj)` chỉ trả về kích thước nông (shallow size) của bản thân đối tượng `list` vỏ ngoài và mảng các con trỏ tham chiếu tới phần tử, không cộng dồn dung lượng bộ nhớ của các list con `[mã, loại, số tiền]` hay chuỗi/số nguyên bên trong