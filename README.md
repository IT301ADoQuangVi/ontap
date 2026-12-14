# VoltGo Station

Bài thực hành cấu trúc dữ liệu và giải thuật: mô phỏng điều phối xe tại trạm sạc VoltGo.

## Yêu cầu

- Python 3.10 trở lên
- pytest để chạy kiểm thử

## Chạy chương trình

```bash
python main.py
```

## Cài pytest và chạy kiểm thử

```bash
python -m pip install pytest
python -m pytest -q
```

## Cấu trúc

- `ctdl.py`: Node, LinkedQueue và LinkedStack.
- `tram_sac.py`: hàng ưu tiên, hàng thường, gọi xe theo tỷ lệ 3:1.
- `lich_sac.py`: đặt/hủy lịch và hoàn tác/làm lại bằng Stack.
- `tien_sac.py`: tính tiền theo bậc giá bằng đệ quy.
- `do_hieu_nang.py`: so sánh ba cách lấy phần tử đầu hàng.
- `ai_thong_ke.py`: lọc và thống kê phiên sạc.
- `test_cua_toi.py`: kiểm thử các chức năng chính.

Đây là bản triển khai độc lập dựa trên mô tả đề bài. Nếu lớp có starter-kit với tên hàm hoặc cấu trúc bắt buộc, cần đối chiếu và điều chỉnh trước khi nộp.
