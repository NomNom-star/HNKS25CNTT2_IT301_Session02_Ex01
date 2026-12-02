# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Bẫy dữ liệu và cách xử lý |
|---|---|---|---|
| 1. Xem danh sách và tổng thu hộ | Không có dữ liệu nhập; dùng danh sách `orders`. | In từng đơn theo thứ tự, có số thứ tự; cuối cùng in `Tổng: <số đơn> đơn, thu hộ <tổng tiền>`. Tiền được định dạng có dấu chấm ngăn cách hàng nghìn và có `đ`. | Nếu danh sách rỗng, in `Danh sách đơn đang trống.` và tổng `0 đơn, thu hộ 0đ`. |
| 2. Thêm đơn | Mã đơn, người nhận, quận và tiền thu hộ được nhập dưới dạng chuỗi. | Mã đơn được bỏ khoảng trắng hai đầu và đổi thành chữ in hoa; tên và quận được bỏ khoảng trắng hai đầu; tiền thu hộ được chuyển thành số nguyên. Thêm đơn vào cuối danh sách và in `Đã thêm đơn <mã>. Hiện có <n> đơn.` | Mã trống: `Mã đơn không được để trống`. Mã đã tồn tại (không phân biệt hoa thường): `Mã đơn <MÃ> đã tồn tại`. Người nhận trống: `Người nhận không được để trống`. Quận trống: `Quận không được để trống`. Tiền âm, số thập phân hoặc không phải số: `Tiền thu hộ phải là số nguyên không âm`. Khi có lỗi, in `Lỗi: <thông báo>` và danh sách không thay đổi. |
| 3. Tra cứu theo mã | Mã đơn dạng chuỗi. | Bỏ khoảng trắng hai đầu, đổi mã tra cứu thành chữ in hoa. Tìm tuần tự từ đầu danh sách, thấy mã thì dừng và in đơn cùng số lần so sánh. | Mã gõ chữ thường hoặc có khoảng trắng vẫn tìm được. Không tìm thấy thì in `Không tìm thấy đơn <mã>` cùng số lần so sánh; trường hợp này phải so sánh hết danh sách. |
| 4. Đếm theo quận | Tên quận dạng chuỗi. | Bỏ khoảng trắng hai đầu và so sánh không phân biệt hoa thường; in `Quận <tên> có <k> đơn.` | Tên quận rỗng sau khi bỏ khoảng trắng: in `Lỗi: Quận không được để trống`. Quận không có đơn thì kết quả là `0`. |
| Menu | Lựa chọn dạng chuỗi. | `1` gọi xem danh sách; `2` gọi thêm đơn; `3` gọi tra cứu; `4` gọi đếm theo quận; `5` thoát chương trình. | `abc`, `7`, `2.5` hoặc Enter không nhập gì đều in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại, không kết thúc chương trình. Khi chọn `5`, in `Đã lưu ca làm việc. Tạm biệt!`. |

## 2. Luồng chương trình

1. Gọi `make_orders()` để lấy bản sao danh sách đơn mẫu, không làm thay đổi dữ liệu mẫu ban đầu.
2. In menu và nhận lựa chọn của nhân viên.
3. Dựa vào lựa chọn:
   - **1:** Duyệt danh sách, in từng đơn và số thứ tự; tính rồi in tổng số đơn và tổng tiền thu hộ.
   - **2:** Nhận bốn trường dữ liệu; kiểm tra mã, người nhận, quận và tiền thu hộ. Chỉ khi tất cả hợp lệ mới thêm đơn vào cuối danh sách. Nếu phát sinh `ValueError`, in thông báo lỗi và quay lại menu.
   - **3:** Chuẩn hóa mã cần tìm; lần lượt so sánh với mã từng đơn từ đầu danh sách. Dừng ngay khi tìm thấy; nếu hết danh sách thì thông báo không tìm thấy. In số lần so sánh trong cả hai trường hợp.
   - **4:** Nhận tên quận, kiểm tra không được để trống, sau đó đếm số đơn có quận trùng khớp không phân biệt hoa thường.
   - **5:** In lời chào tạm biệt và kết thúc vòng lặp.
   - Lựa chọn khác: in thông báo không hợp lệ và tiếp tục vòng lặp.
4. Lặp lại bước 2 đến khi nhân viên chọn chức năng 5.

## 3. Số lần so sánh của chức năng tra cứu

Tìm kiếm tuần tự so sánh mã của từng đơn theo thứ tự từ đầu danh sách. Khi tìm thấy, thuật toán dừng ngay; nếu mã không tồn tại, thuật toán phải kiểm tra toàn bộ danh sách.

| Trường hợp | 5 đơn mẫu | Với `n` đơn |
|---|---:|---:|
| Mã ở đầu danh sách (`GH1001`) | 1 lần | 1 lần (tốt nhất) |
| Mã ở cuối danh sách (`GH1005`) | 5 lần | `n` lần (xấu nhất khi mã tồn tại ở cuối) |
| Mã không có (`GH9999`) | 5 lần | `n` lần |

Với `n` đơn, số lần so sánh tốt nhất là **1** (mã nằm ở vị trí đầu tiên). Số lần so sánh xấu nhất là **`n`** (mã ở cuối hoặc không tồn tại). Nếu danh sách rỗng thì số lần so sánh là 0.

## 4. Big-O thời gian

Gọi `n` là số đơn hiện có trong danh sách.

| Chức năng / hàm nghiệp vụ | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem danh sách và tổng thu hộ (`total_cod`) | `O(n)` | Phải duyệt qua `n` đơn để in danh sách và cộng tiền thu hộ. |
| 2. Thêm đơn (`add_order`) | `O(n)` | Cần duyệt danh sách để kiểm tra mã trùng trước khi thêm. Thao tác thêm vào cuối list là `O(1)` trung bình. |
| 3. Tra cứu đơn (`find_order`) | `O(n)` | Tìm kiếm tuần tự; trường hợp xấu nhất phải so sánh với tất cả `n` đơn. |
| 4. Đếm theo quận (`count_by_district`) | `O(n)` | Cần kiểm tra quận của từng đơn để đếm đủ số đơn phù hợp. |
