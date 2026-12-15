# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 03
- **Họ tên:** Nguyễn Duy Đạt
- **Lớp:** HCM_KS25_CNTT7
- **Link repository:** https://github.com/datllkk456-spec/HCM-K25-CNTT7-CTDL-GT_H01.git
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** 

## 4.6. Thú cưng rời hàng chờ

> Chấm trực tiếp trên file petjoy/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file petjoy/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                                                                                                      [100%]
2 passed in 0.05s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("PJ-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có PJ-111, thú cưng đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng PJ-111, PJ-222, PJ-333; thú cưng cuối rời hàng, sau đó thêm PJ-444
   roi_hang trả True; to_list() = ['PJ-111', 'PJ-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm PJ-444: to_list() = ['PJ-111', 'PJ-222', 'PJ-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng PJ-111, PJ-222; gọi roi_hang("PJ-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['PJ-111', 'PJ-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 thú cưng, thú cưng đó rời hàng | Đúng | |
| TH3. Thú cưng cuối rời hàng, sau đó thêm 1 thú cưng mới | Đúng | |
| TH4. Mã thú cưng không có trong hàng | Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Phải duyệt lần lượt các node từ đầu hàng đến cuối hàng để tìm node cần xóa. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần thay đổi liên kết giữa các node và cập nhật head, tail, _size nếu cần. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp tổng thể vẫn là O(n). Vì dù danh sách liên kết đôi
giúp xóa node trong O(1) khi đã biết node cần xóa, vẫn phải duyệt để
tìm node có giá trị value. 
