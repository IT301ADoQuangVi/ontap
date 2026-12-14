from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []
        self._lich_su = LinkedStack()
        self._lam_lai = LinkedStack()

    def _tim_vi_tri(self, bien_so):
        for i, item in enumerate(self.ds_lich):
            if item == bien_so:
                return i
        return -1

    def dat_lich(self, bien_so):
        if self._tim_vi_tri(bien_so) != -1:
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat", bien_so))
        self._lam_lai.clear()
        return True

    def huy_lich(self, bien_so):
        vi_tri = self._tim_vi_tri(bien_so)
        if vi_tri == -1:
            return False
        self.ds_lich.pop(vi_tri)
        self._lich_su.push(("huy", bien_so, vi_tri))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        loai, bien_so = thao_tac[0], thao_tac[1]
        if loai == "dat":
            vi_tri = self._tim_vi_tri(bien_so)
            if vi_tri != -1:
                self.ds_lich.pop(vi_tri)
        else:
            self.ds_lich.insert(thao_tac[2], bien_so)
        self._lam_lai.push(thao_tac)
        return bien_so

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        loai, bien_so = thao_tac[0], thao_tac[1]
        if loai == "dat":
            self.ds_lich.append(bien_so)
        else:
            vi_tri = self._tim_vi_tri(bien_so)
            if vi_tri != -1:
                self.ds_lich.pop(vi_tri)
        self._lich_su.push(thao_tac)
        return bien_so
