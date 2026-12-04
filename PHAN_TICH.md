# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Thêm giá phiên mới | text (str) | Đã thêm phiên n. | Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000 |
| Xem k phiên gần nhất | k (int) | Danh sách k giá gần nhất và Trung bình k phiên: giá | Lỗi: Số phiên phải là số nguyên dương |
| Xem khi k lớn hơn số phiên | k (int) | Hiển thị toàn bộ giá và trung bình số phiên thực tế | Không báo lỗi |
| Xem danh sách rỗng | prices (list) | Chưa có phiên nào. | Hàm trả về ([], None) |
| Tìm thời điểm mua bán | prices (list) | Mua phiên a, bán phiên b: lãi p mỗi cổ phiếu. | Không có cách mua bán nào có lãi. |
| Đo hiệu năng | sizes (tuple), number (int) | Bảng số phiên, thời gian và bộ nhớ | Không có với bộ dữ liệu quy định |
| Thoát | choice = "5" | Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt! | Không có |
| Menu sai | choice (str) | Không có | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

- Bước 1: Khởi tạo danh sách giá bằng make_prices().
- Bước 2: Hiển thị menu chính.
- Bước 3: Nhập lựa chọn từ người dùng.
- Bước 4: Xử lý lựa chọn:
  - Chọn 1: Nhập giá, kiểm tra giá hợp lệ và thêm vào cuối danh sách.
  - Chọn 2: Nhập số phiên k, kiểm tra k là số nguyên dương, lấy k phiên gần nhất và tính trung bình làm tròn xuống.
  - Chọn 3: Duyệt danh sách một lượt để tìm phiên mua và phiên bán có lãi lớn nhất.
  - Chọn 4: Tạo dữ liệu giả lập, đo thời gian bằng timeit và bộ nhớ bằng sys.getsizeof.
  - Chọn 5: In thông báo và kết thúc chương trình.
  - Chọn sai: In thông báo lựa chọn không hợp lệ.
- Bước 5: Nếu xảy ra ValueError thì in thông báo lỗi và tiếp tục chương trình.
- Bước 6: Quay lại menu chính cho đến khi người dùng chọn thoát.

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | n(n-1)/2 cặp, mỗi cặp kiểm tra lãi | O(n²) | 124.999.750.000 cặp, khoảng 3,47 giờ nếu xử lý 10 triệu cặp/giây |
| Một lượt | n-1 lần tính lãi, 2(n-1) lần so sánh | O(n) | 499.999 lượt lặp, khoảng 28,67 ms theo phép đo tham khảo |

Cách thử mọi cặp sử dụng hai vòng lặp lồng nhau để xét tất cả phiên mua và phiên bán. Khi số phiên tăng gấp đôi thì số phép tính tăng gần gấp bốn.

Cách một lượt chỉ lưu giá thấp nhất đã gặp, phiên mua tương ứng và kết quả có lãi tốt nhất. Khi số phiên tăng gấp đôi thì số thao tác tăng gần gấp đôi.

Bộ nhớ phụ của thuật toán best_trade là O(1) vì chỉ sử dụng một số lượng cố định biến, không tạo danh sách mới.

### Chạy tay trên 10 phiên mẫu

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | 97.500 | Phiên 1: 97.500 | 0 |
| 2 | 98.200 | Phiên 1: 97.500 | 700 |
| 3 | 96.800 | Phiên 3: 96.800 | 700 |
| 4 | 95.400 | Phiên 4: 95.400 | 700 |
| 5 | 99.100 | Phiên 4: 95.400 | 3.700 |
| 6 | 101.300 | Phiên 4: 95.400 | 5.900 |
| 7 | 100.200 | Phiên 4: 95.400 | 5.900 |
| 8 | 102.800 | Phiên 4: 95.400 | 7.400 |
| 9 | 101.900 | Phiên 4: 95.400 | 7.400 |
| 10 | 103.500 | Phiên 4: 95.400 | 8.100 |

Kết quả: best_trade(prices) trả về (4, 10, 8100).

Mua phiên 4 với giá 95.400đ và bán phiên 10 với giá 103.500đ.

Lãi lớn nhất = 103.500 - 95.400 = 8.100đ.

### Xử lý các trường hợp đặc biệt

- Danh sách rỗng hoặc chỉ có một phiên: trả về None.
- Giá giảm dần hoặc không đổi: trả về None.
- Nhiều phiên bán có cùng mức lãi: giữ phiên bán sớm nhất bằng điều kiện profit > best_profit.
- Nhiều phiên mua có cùng giá thấp nhất: giữ phiên mua sớm nhất bằng điều kiện price < min_price.
- Phiên bán phải sau phiên mua: tính lãi trước khi cập nhật giá mua thấp nhất.

## 4. Số đo trên máy của bạn

Phiên bản Python tham khảo: Python 3.13.5.

Máy đo: môi trường thực thi ChatGPT, chưa phải máy cá nhân.

Mỗi kích thước dữ liệu được chạy 5 lần và lấy thời gian trung bình của một lần chạy.

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | 2,94 | 444376 |
| 100.000 | 5,75 | 800984 |
| 200.000 | 11,19 | 1624056 |

### So sánh khi dữ liệu tăng gấp đôi

| Kích thước | Thời gian tăng | Bộ nhớ list tăng |
|---|---|---|
| 50.000 lên 100.000 | 1,96 lần | 1,80 lần |
| 100.000 lên 200.000 | 1,94 lần | 2,03 lần |

Nhận xét:

- Khi số phiên tăng gấp đôi, thời gian thực thi tăng gần gấp đôi, phù hợp với độ phức tạp O(n).
- Bộ nhớ của list tăng gần tuyến tính theo số lượng phần tử.
- Tỷ lệ bộ nhớ không luôn đúng bằng 2 vì Python có cơ chế cấp phát dư dung lượng cho list.

### getsizeof có tính bộ nhớ của các số bên trong không?

Không. sys.getsizeof(prices) chỉ tính kích thước trực tiếp của đối tượng list, bao gồm thông tin quản lý list và vùng lưu các tham chiếu đến phần tử.

Nó không tính kích thước của các đối tượng số nguyên mà list đang tham chiếu đến.

Nếu muốn ước tính cả bộ nhớ của các số nguyên, có thể sử dụng:

`sys.getsizeof(prices) + sum(sys.getsizeof(p) for p in prices)`

Cách tính này có thể đếm trùng nếu nhiều phần tử tham chiếu đến cùng một đối tượng số nguyên.

Kết luận: thuật toán một lượt duyệt có độ phức tạp thời gian O(n), bộ nhớ phụ O(1), phù hợp với yêu cầu xử lý dữ liệu lớn.