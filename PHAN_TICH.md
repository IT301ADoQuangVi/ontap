# Phân tích cấu trúc dữ liệu và độ phức tạp

| Chức năng | Cấu trúc | Độ phức tạp |
|---|---|---|
| Thêm xe vào cuối hàng | LinkedQueue có tail | O(1) |
| Lấy xe đầu hàng | LinkedQueue | O(1) |
| Tìm và cho xe rời hàng | LinkedQueue | O(n) |
| Thêm/lấy phần tử Stack | LinkedStack | O(1) |
| Kiểm tra xe đã có lịch | List | O(n) |
| Đặt lịch | List + Stack | O(n) |
| Hủy lịch | List + Stack | O(n) |
| Hoàn tác/làm lại lịch | List + Stack | O(n) |
| Lọc phiên sạc | List comprehension | O(n) |
| Tính tiền theo bậc | Đệ quy theo số bậc giá | O(k), k là số bậc |

## Lựa chọn cấu trúc

- Queue phù hợp với nguyên tắc FIFO: xe đến trước được phục vụ trước trong cùng một nhóm.
- Hai Queue riêng giúp tách xe pin thấp (ưu tiên) khỏi xe thường.
- Bộ đếm số xe ưu tiên liên tiếp giới hạn việc chờ của hàng thường theo quy tắc 3:1.
- Stack phù hợp với hoàn tác/làm lại vì thao tác gần nhất được xử lý trước.
- Deque có `maxlen=5` lưu lịch sử năm xe gần nhất, tự loại phần tử cũ khi thêm phần tử mới.

## So sánh lấy phần tử đầu

- `list.pop(0)`: O(n), vì các phần tử còn lại phải dịch chuyển.
- `LinkedQueue.dequeue()`: O(1), cập nhật head.
- `deque.popleft()`: O(1) trung bình, được tối ưu cho thao tác ở hai đầu.

Các phép đo thời gian phụ thuộc máy chạy và không đại diện cho mọi môi trường.
