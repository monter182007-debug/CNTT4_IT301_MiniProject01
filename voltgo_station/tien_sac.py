"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce().
    Ví dụ: tien_sac(35) = 10*3500 + 20*4000 + 5*4500 = 137500; tien_sac(0) = 0."""
    if type(kwh) is not int or kwh < 0:
        raise ValueError("kWh phải là số nguyên không âm")

    def tinh_tien(so_kwh, vi_tri):
        if so_kwh == 0:
            return 0
        if vi_tri >= len(bang_gia):
            raise ValueError("Bảng giá không đủ bậc")

        gioi_han, don_gia = bang_gia[vi_tri]
        if gioi_han is None:
            return so_kwh * don_gia
        if type(gioi_han) is not int or gioi_han <= 0:
            raise ValueError("Bậc giá không hợp lệ")
        if so_kwh <= gioi_han:
            return so_kwh * don_gia
        return gioi_han * don_gia + tinh_tien(so_kwh - gioi_han, vi_tri + 1)

    return tinh_tien(kwh, 0)


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
