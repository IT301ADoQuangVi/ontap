import re
from collections import deque
from ctdl import LinkedQueue


def chuan_hoa_bien_so(bien_so_text):
    if not isinstance(bien_so_text, str):
        raise ValueError("Biển số không hợp lệ")
    bien_so = bien_so_text.strip().upper().replace(" ", "")
    if re.fullmatch(r"\d{2}[A-Z]-\d{3}\.\d{2}", bien_so) is None:
        raise ValueError("Biển số không hợp lệ")
    return bien_so


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.gan_day = deque(maxlen=5)
        self._uu_tien_lien_tiep = 0

    def _da_co_xe(self, bien_so):
        current = self.hang_uu_tien.head
        while current is not None:
            if current.value == bien_so:
                return True
            current = current.next
        current = self.hang_thuong.head
        while current is not None:
            if current.value == bien_so:
                return True
            current = current.next
        return False

    def xe_den(self, bien_so_text, pin_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        try:
            if isinstance(pin_text, bool):
                raise ValueError
            pin = int(str(pin_text).strip())
            if str(pin) != str(pin_text).strip():
                raise ValueError
        except (TypeError, ValueError):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if pin < 0 or pin > 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if self._da_co_xe(bien_so):
            raise ValueError("Xe đã có trong hàng chờ")
        if pin < 20:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)
        self.hang_thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        co_uu_tien = not self.hang_uu_tien.is_empty()
        co_thuong = not self.hang_thuong.is_empty()
        if not co_uu_tien and not co_thuong:
            return None
        if co_uu_tien and (self._uu_tien_lien_tiep < 3 or not co_thuong):
            bien_so = self.hang_uu_tien.dequeue()
            self._uu_tien_lien_tiep += 1
        else:
            bien_so = self.hang_thuong.dequeue()
            self._uu_tien_lien_tiep = 0
        self.gan_day.append(bien_so)
        return bien_so

    def so_xe_cho(self):
        return self.hang_uu_tien.size(), self.hang_thuong.size()

    def roi_hang(self, bien_so_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if self.hang_uu_tien.roi_hang(bien_so):
            return True
        return self.hang_thuong.roi_hang(bien_so)
