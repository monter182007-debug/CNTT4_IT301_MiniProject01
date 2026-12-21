# PHÂN TÍCH VÀ THIẾT KẾ – VOLTGO STATION

- **Họ tên:** Thân Văn Minh Tuyến
- **Lớp:** CNTT4
- **Link repository:** [github.com/monter182007-debug/CNTT4_IT301_MiniProject01](https://github.com/monter182007-debug/CNTT4_IT301_MiniProject01)
- **Máy đo:** Intel Core i7-8750H, Windows 10 Pro, Python 3.14.5

## 1. Cấu trúc dữ liệu đã chọn

| Chức năng                                     | Cấu trúc và Big-O chính                                                                       | Lý do chọn                                                                           | Phương án đã loại                                                               |
| ----------------------------------------------- | ------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| Hàng chờ xe (FR-01, FR-05)                    | Hàng đợi liên kết đơn `LinkedQueue`; thêm/lấy đầu O(1)                               | Giữ đúng thứ tự xe đến; có `head` và `tail` nên thêm cuối nhanh        | List với `pop(0)` phải dời phần tử, O(n)                                       |
| Gọi xe ưu tiên/thường luân phiên (FR-06) | Hai `LinkedQueue` và biến đếm số xe ưu tiên liên tiếp; chọn/lấy xe O(1)              | Mỗi nhóm vẫn FIFO; biến đếm giúp sau tối đa 3 xe ưu tiên gọi 1 xe thường | Một list cần tìm/xóa xe phù hợp O(n); heap không giữ FIFO đơn giản         |
| Xe rời hàng (FR-07)                           | Duyệt và xóa node trong `LinkedQueue`, O(n)                                                  | Tìm đúng xe theo biển số mà không cần cấu trúc phụ                          | Mảng/list cũng phải tìm tuyến tính; bảng băm phức tạp hơn mức cần thiết |
| Đặt/hủy lịch, Hoàn tác/Làm lại (FR-03)  | List lịch sạc và hai `LinkedStack` lưu thao tác; stack push/pop O(1), cập nhật list O(n) | Hoàn tác và làm lại luôn xử lý thao tác gần nhất trước (LIFO)             | Sao chép toàn bộ lịch sau mỗi thao tác tốn O(n) bộ nhớ mỗi lần             |
| Năm xe vừa gọi gần nhất (FR-06)            | `deque(maxlen=5)`; thêm xe O(1)                                                                | Tự bỏ xe cũ nhất khi vượt quá 5 phần tử                                       | List phải tự xóa phần tử đầu; không cần lưu cả lịch sử dài              |
| Tính tiền theo bậc (FR-08)                   | List các cặp (giới hạn, đơn giá), xử lý đệ quy; O(k) với k bậc giá                  | Bảng giá dễ đọc và có thể thay đổi; hàm đi lần lượt qua từng bậc      | Nhiều `if/elif` riêng cho từng ngưỡng khó bảo trì hơn                      |

## 2. Big-O của các phương thức chính

| Phương thức                                               |                            Big-O xấu nhất | Giải thích                                                           |
| ------------------------------------------------------------ | ------------------------------------------: | ---------------------------------------------------------------------- |
| `LinkedQueue.enqueue`, `dequeue`, `peek`, `size`     |                                        O(1) | Thao tác tại đầu/cuối hoặc đọc biến đếm                     |
| `LinkedQueue.roi_hang`, `to_list`                        |                                        O(n) | Có thể phải duyệt toàn bộ hàng                                  |
| `LinkedStack.push`, `pop`, `peek`, `size`, `clear` |                                        O(1) | Thao tác tại node đầu; `clear` chỉ bỏ liên kết đầu         |
| `LichSac.dat_lich`                                         |                                        O(n) | Kiểm tra biển số đã có trước khi thêm                         |
| `LichSac.huy_lich`                                         |                                        O(n) | Tìm vị trí trong list và dịch phần tử khi xóa                  |
| `LichSac.hoan_tac`, `lam_lai`                            |                                        O(n) | Stack thao tác O(1), nhưng cập nhật list lịch có thể O(n)       |
| `TramSac.xe_den`                                           |                                        O(n) | Cần kiểm tra biển số có trong hai hàng trước khi xếp          |
| `TramSac.goi_xe`, `so_xe_cho`                            |                                        O(1) | Chọn hàng và lấy xe ở đầu; đọc kích thước hai hàng        |
| `TramSac.roi_hang`                                         |                                        O(n) | Tìm biển số trong các node của hàng                              |
| `tien_sac`                                                 |                                        O(k) | Đệ quy qua tối đa k bậc giá; stack đệ quy O(k)                 |
| `ai_tong_kwh`                                              |                                        O(n) | Cộng một lần cho mỗi phiên                                        |
| `ai_bo_phien_xong`                                         |                                      O(n²) | Vừa duyệt vừa xóa phần tử khỏi list                             |
| `ai_dem_luot`                                              |                                      O(n²) | Với mỗi biển số, tạo list kiểm tra và gọi `count`            |
| `bo_phien_xong`                                            |                                        O(n) | Duyệt một lần và tạo list kết quả                               |
| `do_goi_het`                                               | List O(n²); `LinkedQueue`/`deque` O(n) | Lấy đầu list phải dịch phần tử; hai hàng đợi lấy đầu O(1) |

## 3. Đo hiệu năng hàng đợi (FR-09)

Đo bằng `do_goi_het` trong `voltgo_station/do_hieu_nang.py`. Dữ liệu được chuẩn bị trước khi tính giờ; mỗi phép đo dùng `timeit` một lần. Bảng dưới đây là **trung vị của 3 lần chạy** trên máy ghi ở đầu tài liệu.

|      n | List `pop(0)` (ms) | `LinkedQueue.dequeue()` (ms) | `deque.popleft()` (ms) |
| -----: | -------------------: | -----------------------------: | -----------------------: |
|  4.000 |                  1,4 |                            1,8 |                      0,4 |
|  8.000 |                  9,3 |                            5,4 |                      0,9 |
| 16.000 |                 21,0 |                            9,0 |                      1,4 |
| 32.000 |                 92,7 |                           21,7 |                      3,4 |

Khi `n` tăng gấp đôi, thời gian list tăng khoảng 2,3–6,6 lần; lần tăng từ 16.000 lên 32.000 là khoảng 4,4 lần, gần với O(n²). `LinkedQueue` và `deque` dao động quanh mức tăng 2 lần, phù hợp với O(n). Có dao động giữa các lần chạy vì mỗi lần chỉ đo một lượt và thời gian ngắn; vì vậy nên xem đây là minh họa, không phải con số cố định. Với thao tác lấy xe đầu hàng, nên dùng hàng đợi liên kết hoặc `deque`, không dùng `list.pop(0)`.

## 4. Phân tích ba hàm `ai_*`

| Hàm                           | Cách hoạt động và độ phức tạp                                                                                  | Ưu điểm, nhược điểm                                                                                                   |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `ai_tong_kwh(ds_phien)`      | Duyệt từng phiên và cộng `kwh`; O(n), bộ nhớ phụ O(1)                                                         | Ngắn, đúng yêu cầu nếu mỗi dict có khóa `kwh`; thiếu khóa sẽ gây `KeyError`                                 |
| `ai_bo_phien_xong(ds_phien)` | Duyệt list, gặp phiên `"xong"` thì gọi `remove`; xấu nhất O(n²)                                             | Có thể bỏ sót phiên `"xong"` liền nhau do xóa trong lúc duyệt; đồng thời làm thay đổi list đầu vào       |
| `ai_dem_luot(ds_bien_so)`    | Với mỗi biển số chưa có trong kết quả, đếm bằng `count`; O(n²), bộ nhớ O(u) với u biển số khác nhau | Kết quả giữ thứ tự xuất hiện đầu tiên và đếm đúng, nhưng lặp lại nhiều lần nên chậm khi dữ liệu lớn |

Hàm sửa `bo_phien_xong` tạo list mới, duyệt phiên đúng một lần và chỉ thêm phiên có trạng thái khác `"xong"`. Vì vậy hàm chạy O(n), giữ nguyên thứ tự và không sửa list ban đầu. Ba hàm `ai_*` gốc được giữ làm mẫu đánh giá theo yêu cầu trong file starter.
