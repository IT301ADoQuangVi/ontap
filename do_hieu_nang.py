from collections import deque
from timeit import timeit
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    ket_qua = []
    for n in cac_n:
        du_lieu_list = list(range(n))
        du_lieu_queue = LinkedQueue()
        du_lieu_deque = deque(range(n))
        for value in range(n):
            du_lieu_queue.enqueue(value)

        ms_list = timeit(
            lambda: [du_lieu_list.pop(0) for _ in range(n)],
            number=1
        ) * 1000
        ms_linked = timeit(
            lambda: [du_lieu_queue.dequeue() for _ in range(n)],
            number=1
        ) * 1000
        ms_deque = timeit(
            lambda: [du_lieu_deque.popleft() for _ in range(n)],
            number=1
        ) * 1000
        ket_qua.append((
            n, round(ms_list, 1), round(ms_linked, 1), round(ms_deque, 1)
        ))
    return ket_qua
