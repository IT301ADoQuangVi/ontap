BANG_GIA = [
    (10, 3500),
    (20, 4000),
    (None, 4500)
]


def tien_sac(kwh, bang_gia=BANG_GIA):
    if not isinstance(kwh, int) or isinstance(kwh, bool) or kwh < 0:
        raise ValueError("Số kWh không hợp lệ")

    def tinh(so_con_lai, bac):
        if so_con_lai == 0 or bac >= len(bang_gia):
            return 0
        gioi_han, don_gia = bang_gia[bac]
        if gioi_han is None:
            return so_con_lai * don_gia
        dung_trong_bac = min(so_con_lai, gioi_han)
        return dung_trong_bac * don_gia + tinh(
            so_con_lai - dung_trong_bac, bac + 1
        )

    return tinh(kwh, 0)


def dinh_dang_tien(so_tien):
    return f"{so_tien:,}".replace(",", ".")
