def ai_tom_tat_phien(ds_phien):
    tong = len(ds_phien)
    xong = sum(
        1 for phien in ds_phien
        if phien.get("trang_thai") == "xong"
    )
    return {
        "tong": tong,
        "xong": xong,
        "chua_xong": tong - xong
    }


def ai_canh_bao_pin(ds_phien):
    return [
        phien for phien in ds_phien
        if isinstance(phien.get("pin"), int) and phien["pin"] < 20
    ]


def ai_goi_y_uu_tien(ds_phien):
    return [
        phien for phien in ds_phien
        if phien.get("trang_thai") != "xong"
    ]


def bo_phien_xong(ds_phien):
    return [
        phien for phien in ds_phien
        if phien.get("trang_thai") != "xong"
    ]
