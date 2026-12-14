import pytest
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac
from ai_thong_ke import bo_phien_xong


def test_queue_empty_and_errors():
    queue = LinkedQueue()
    assert queue.is_empty()
    assert queue.size() == 0
    with pytest.raises(IndexError):
        queue.dequeue()
    with pytest.raises(IndexError):
        queue.peek()


def test_queue_enqueue_dequeue_and_reuse():
    queue = LinkedQueue()
    queue.enqueue("A")
    queue.enqueue("B")
    assert queue.dequeue() == "A"
    assert queue.dequeue() == "B"
    assert queue.is_empty()
    queue.enqueue("C")
    assert queue.peek() == "C"


def test_queue_remove_head_middle_tail():
    queue = LinkedQueue()
    for value in ["A", "B", "C", "D"]:
        queue.enqueue(value)
    assert queue.roi_hang("A")
    assert queue.roi_hang("C")
    assert queue.roi_hang("D")
    assert queue.to_list() == ["B"]
    assert queue.dequeue() == "B"
    assert queue.tail is None


def test_stack_lifo_and_clear():
    stack = LinkedStack()
    stack.push(1)
    stack.push(2)
    assert stack.pop() == 2
    stack.clear()
    assert stack.is_empty()


def test_stack_empty_errors():
    stack = LinkedStack()
    with pytest.raises(IndexError):
        stack.pop()
    with pytest.raises(IndexError):
        stack.peek()


def test_schedule_duplicate_and_cancel():
    schedule = LichSac()
    schedule.dat_lich("51K-123.45")
    with pytest.raises(ValueError):
        schedule.dat_lich("51K-123.45")
    assert schedule.huy_lich("51K-123.45")
    assert not schedule.huy_lich("51K-123.45")


def test_schedule_undo_redo_and_new_action():
    schedule = LichSac()
    schedule.dat_lich("51K-123.45")
    assert schedule.hoan_tac() == "51K-123.45"
    assert schedule.ds_lich == []
    assert schedule.lam_lai() == "51K-123.45"
    assert schedule.ds_lich == ["51K-123.45"]
    schedule.hoan_tac()
    schedule.dat_lich("51K-999.99")
    assert schedule.lam_lai() is None


def test_priority_dispatch_three_to_one():
    station = TramSac()
    for i in range(1, 5):
        station.xe_den(f"51K-12{i}.45", "10")
    station.xe_den("51K-999.45", "80")
    called = [station.goi_xe() for _ in range(4)]
    assert called == [
        "51K-121.45", "51K-122.45", "51K-123.45", "51K-999.45"
    ]


def test_recursive_charging_fee():
    assert tien_sac(10) == 35000
    assert tien_sac(30) == 115000
    assert tien_sac(35) == 137500
    with pytest.raises(ValueError):
        tien_sac(-1)


def test_filter_finished_sessions_without_mutation():
    sessions = [
        {"id": 1, "trang_thai": "xong"},
        {"id": 2, "trang_thai": "dang_sac"},
        {"id": 3, "trang_thai": "cho"},
    ]
    original = [item.copy() for item in sessions]
    assert [item["id"] for item in bo_phien_xong(sessions)] == [2, 3]
    assert sessions == original
