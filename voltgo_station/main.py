"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        try:
            lua_chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            return

        if lua_chon == "0":
            print("Tạm biệt!")
            return

        try:
            if lua_chon == "1":
                bien_so = input("Nhập biển số: ")
                pin = input("Nhập pin (%): ")
                loai_hang, bien_so = tram.xe_den(bien_so, pin)
                if loai_hang == "uu_tien":
                    print(f"Đã xếp {bien_so} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bien_so} vào hàng thường.")
            elif lua_chon == "2":
                bien_so = tram.goi_xe()
                if bien_so is None:
                    print("Không có xe trong hàng chờ.")
                else:
                    print(f"Mời xe {bien_so} vào trụ sạc.")
            elif lua_chon == "3":
                bien_so = input("Nhập biển số xe rời hàng: ")
                if tram.roi_hang(bien_so):
                    print(f"Đã cho xe {chuan_hoa_bien_so(bien_so)} rời hàng chờ.")
                else:
                    print("Không tìm thấy xe trong hàng chờ.")
            elif lua_chon == "4":
                uu_tien, thuong = tram.hang_uu_tien.to_list(), tram.hang_thuong.to_list()
                print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
                print(f"Thường ({len(thuong)}): {noi(thuong)}")
                print("Xe vừa gọi: " + noi(list(tram.gan_day)))
            elif lua_chon == "5":
                bien_so = input("Nhập biển số: ")
                bien_so = chuan_hoa_bien_so(bien_so)
                lich.dat_lich(bien_so)
                print(f"Đã đặt lịch cho {bien_so}.")
            elif lua_chon == "6":
                bien_so = input("Nhập biển số: ")
                bien_so = chuan_hoa_bien_so(bien_so)
                if lich.huy_lich(bien_so):
                    print(f"Đã huỷ lịch cho {bien_so}.")
                else:
                    print(f"Không tìm thấy lịch của {bien_so}.")
            elif lua_chon == "7":
                bien_so = lich.hoan_tac()
                if bien_so is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif lua_chon == "8":
                bien_so = lich.lam_lai()
                if bien_so is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bien_so}.")
            elif lua_chon == "9":
                try:
                    kwh = int(input("Nhập số kWh: "))
                except ValueError:
                    raise ValueError("kWh phải là số nguyên không âm")
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
            elif lua_chon == "10":
                ket_qua = do_goi_het([1000, 2000, 4000, 8000])
                print("n | list (ms) | LinkedQueue (ms) | deque (ms)")
                for dong in ket_qua:
                    print(f"{dong[0]} | {dong[1]} | {dong[2]} | {dong[3]}")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError as loi:
            print(str(loi))

        print()


if __name__ == "__main__":
    main()
