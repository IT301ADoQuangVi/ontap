from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het


def in_menu():
    print("\n========== VOLTGO STATION ==========")
    print("1. Xe đến đăng ký sạc")
    print("2. Gọi xe tiếp theo")
    print("3. Xe rời hàng chờ")
    print("4. Xem hàng chờ")
    print("5. Đặt lịch sạc")
    print("6. Hủy lịch sạc")
    print("7. Hoàn tác lịch sạc")
    print("8. Làm lại thao tác lịch sạc")
    print("9. Tính tiền sạc")
    print("10. Đo hiệu năng hàng đợi")
    print("0. Thoát")


def in_lich(lich):
    print("Lịch sạc:", lich.ds_lich if lich.ds_lich else "Trống")


def nhap_so_nguyen(thong_bao):
    raw = input(thong_bao).strip()

    try:
        return int(raw)
    except ValueError:
        raise ValueError("Dữ liệu phải là số nguyên")


def chay():
    tram = TramSac()
    lich = LichSac()

    while True:
        in_menu()
        lua_chon = input("Chọn chức năng: ").strip()

        try:
            match lua_chon:
                case "0":
                    print("Đã thoát chương trình.")
                    break

                case "1":
                    bien_so = input("Nhập biển số xe: ")
                    pin = input("Nhập phần trăm pin: ")

                    loai, xe = tram.xe_den(bien_so, pin)

                    if loai == "uu_tien":
                        print(f"Xe {xe} được đưa vào hàng ưu tiên.")
                    else:
                        print(f"Xe {xe} được đưa vào hàng thường.")

                case "2":
                    xe = tram.goi_xe()

                    if xe is None:
                        print("Hiện không có xe trong hàng chờ.")
                    else:
                        print(f"Mời xe {xe} vào trạm sạc.")

                case "3":
                    bien_so = input("Nhập biển số xe cần rời hàng: ")

                    if tram.roi_hang(bien_so):
                        print("Đã xóa xe khỏi hàng chờ.")
                    else:
                        print("Không tìm thấy xe trong hàng chờ.")

                case "4":
                    print("Hàng ưu tiên:", tram.hang_uu_tien.to_list())
                    print("Hàng thường:", tram.hang_thuong.to_list())
                    print("5 xe gần đây:", list(tram.gan_day))

                case "5":
                    bien_so = chuan_hoa_bien_so(input("Nhập biển số xe: "))
                    lich.dat_lich(bien_so)

                    print(f"Đã đặt lịch sạc cho xe {bien_so}.")
                    in_lich(lich)

                case "6":
                    bien_so = chuan_hoa_bien_so(
                        input("Nhập biển số xe cần hủy: ")
                    )

                    if lich.huy_lich(bien_so):
                        print(f"Đã hủy lịch sạc của xe {bien_so}.")
                    else:
                        print("Lỗi: Không có lịch của xe này.")
                        in_lich(lich)

                case "7":
                    xe = lich.hoan_tac()

                    if xe is None:
                        print("Không có thao tác để hoàn tác.")
                    else:
                        print(f"Đã hoàn tác thao tác với xe {xe}.")

                    in_lich(lich)

                case "8":
                    xe = lich.lam_lai()

                    if xe is None:
                        print("Không có thao tác để làm lại.")
                    else:
                        print(f"Đã làm lại thao tác với xe {xe}.")

                    in_lich(lich)

                case "9":
                    kwh = nhap_so_nguyen("Nhập số kWh đã sạc: ")

                    if not 1 <= kwh <= 200:
                        raise ValueError(
                            "Số kWh phải là số nguyên từ 1 đến 200"
                        )

                    so_tien = tien_sac(kwh)
                    print(f"Tiền sạc: {dinh_dang_tien(so_tien)} đồng")

                case "10":
                    cac_n = [1000, 5000, 10000]

                    print("n | list.pop(0) ms | LinkedQueue ms | deque.popleft ms")

                    for dong in do_goi_het(cac_n):
                        print(*dong, sep=" | ")

                case _:
                    print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

        except (ValueError, IndexError) as loi:
            print(f"Lỗi: {loi}")

        print()


if __name__ == "__main__":
    chay()
