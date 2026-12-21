# NHẬT KÝ DÙNG AI – VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ                                                                | Dùng cho mục nào                                                               |
| --- | --------- | ---------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| 1   | Gemini    | [share.gemini.google/pnLHOTMfuDo0](https://share.gemini.google/pnLHOTMfuDo0)  | Kiểm chứng lỗi `ai_bo_phien_xong`, Big-O, edge cases và rà soát nhật ký |

## 2. Đánh giá ba hàm `ai_*`

| Hàm                 | Quyết định  | Lý do                                                                                                                                                                          |
| -------------------- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ai_tong_kwh`      | **Giữ** | Duyệt và cộng kWh đơn giản, đúng yêu cầu với dữ liệu có đủ khóa `kwh`.                                                                                       |
| `ai_bo_phien_xong` | **Sửa** | Xóa phần tử ngay trong lúc duyệt có thể bỏ sót phiên liền nhau và làm thay đổi list gốc. Bản sửa `bo_phien_xong` tạo list mới, chạy O(n).                |
| `ai_dem_luot`      | **Giữ** | Kết quả đếm đúng và giữ thứ tự xuất hiện đầu tiên; chấp nhận được với dữ liệu nhỏ. Nhược điểm là O(n²), nên cân nhắc sửa nếu dữ liệu lớn. |

Không loại bỏ hàm nào: cả ba được giữ trong file làm nội dung để phân tích. File starter yêu cầu không sửa trực tiếp ba hàm `ai_*`; bản sửa bộ lọc được viết riêng thành `bo_phien_xong`.

## 3. Một lỗi do AI viết và cách kiểm tra

Đoạn gây lỗi trong `ai_bo_phien_xong`:

```python
for phien in ds_phien:
    if phien["trang_thai"] == "xong":
        ds_phien.remove(phien)
```

Khi xóa phần tử, các phần tử phía sau dịch sang trái nhưng vòng lặp vẫn chuyển sang vị trí tiếp theo. Vì vậy, với hai phiên `"xong"` liền nhau, phiên thứ hai có thể bị bỏ qua. Test `test_ai_bo_phien_xong_loi_khi_hai_phien_xong_lien_tiep` trong `test_cua_toi.py` kiểm tra trường hợp này và cũng xác nhận list đầu vào bị thay đổi. Bản sửa `bo_phien_xong` tạo list kết quả riêng nên không gặp lỗi trên.

## 4. Các trường hợp biên đã kiểm chứng

Các trường hợp dưới đây được kiểm tra trong `voltgo_station/test_cua_toi.py` và `test_cong_khai.py`:

- Queue/stack rỗng; xóa đầu, giữa, cuối, phần tử không tồn tại; kiểm tra `head`, `tail` và kích thước sau khi xóa.
- Undo/redo khi lịch sử rỗng; khôi phục đúng vị trí của lịch bị hủy; thao tác mới xóa lịch sử redo; đặt lịch trùng không ghi thêm lịch sử.
- Pin ở hai phía ngưỡng ưu tiên (19 và 20), pin âm/quá 100/không phải số nguyên/rỗng; biển số sai định dạng; xe trùng; gọi xe luân phiên sau ba lượt ưu tiên.
- Tính tiền với 0 kWh, đúng ranh giới bậc 10 kWh, qua bậc giá và dữ liệu âm/không nguyên.
- Bộ lọc giữ thứ tự, không sửa list gốc; hai phiên `"xong"` liền nhau làm lộ lỗi của hàm AI.
- Benchmark với `n = 0, 1, 3` để kiểm tra kết quả rỗng và định dạng mỗi dòng kết quả.
