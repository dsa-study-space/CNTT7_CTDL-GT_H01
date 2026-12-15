"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục petjoy: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_thu_cung_cuoi_hang():
    q = LinkedQueue()
    for ma in ["PJ-111", "PJ-222", "PJ-333"]:
        q.enqueue(ma)
    assert q.roi_hang("PJ-333") is True
    assert q.tail.value == "PJ-222"
    q.enqueue("PJ-444")  # bản quên cập nhật tail sẽ làm mất PJ-444
    assert q.to_list() == ["PJ-111", "PJ-222", "PJ-444"]
    assert q.size() == 3


def test_roi_thu_cung_dau_hang():
    q = LinkedQueue()
    q.enqueue("PJ-111")
    q.enqueue("PJ-222")
    assert q.roi_hang("PJ-111") is True
    assert q.head.value == "PJ-222"
    assert q.dequeue() == "PJ-222"  # bản bỏ qua thú cưng đầu hàng sẽ trả PJ-111
    assert q.is_empty()