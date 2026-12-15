"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục petjoy: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue

def test_roi_thu_cung_cuoi_hang():
    # Tạo hàng đợi mới
    q = LinkedQueue()

    # Thêm 3 thú cưng
    q.enqueue("PET01")
    q.enqueue("PET02")
    q.enqueue("PET03")

    # Cho thú cưng cuối hàng rời hàng
    assert q.roi_hang("PET03") is True

    # Thêm thú cưng mới
    q.enqueue("PET04")

    # Kiểm tra thứ tự các thú cưng còn lại
    assert q.to_list() == ["PET01", "PET02", "PET04"]

def test_roi_thu_cung_dau_hang():
    # Tạo hàng đợi mới
    q = LinkedQueue()

    # Thêm 2 thú cưng
    q.enqueue("PET01")
    q.enqueue("PET02")

    # Cho thú cưng đầu hàng rời hàng
    assert q.roi_hang("PET01") is True

    # Kiểm tra thú cưng tiếp theo được lấy ra
    assert q.dequeue() == "PET02"