"""Kiểm thử các trường hợp biên cho cấu trúc dữ liệu và chức năng VoltGo."""
import pytest

from ai_thong_ke import ai_bo_phien_xong, bo_phien_xong
from ctdl import LinkedQueue, LinkedStack
from do_hieu_nang import do_goi_het
from lich_sac import LichSac
from tien_sac import tien_sac
from tram_sac import TramSac


def test_queue_rong_va_bo_phan_tu_dau_cuoi():
    queue = LinkedQueue()
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        queue.dequeue()
    assert queue.roi_hang("missing") is False

    queue.enqueue("A")
    queue.enqueue("B")
    assert queue.roi_hang("A") is True
    assert queue.roi_hang("B") is True
    assert queue.is_empty()
    assert queue.size() == 0
    assert queue.head is None
    assert queue.tail is None


def test_stack_rong_clear_va_cap_nhat_size():
    stack = LinkedStack()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        stack.pop()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        stack.peek()

    stack.push(1)
    stack.push(2)
    stack.clear()
    assert stack.is_empty()
    assert stack.size() == 0


def test_lich_hoan_tac_lam_lai_va_xoa_lam_lai_khi_co_thao_tac_moi():
    schedule = LichSac()
    assert schedule.hoan_tac() is None
    assert schedule.lam_lai() is None
    schedule.dat_lich("A")
    schedule.dat_lich("B")
    assert schedule.huy_lich("A") is True
    assert schedule.hoan_tac() == "A"
    assert schedule.ds_lich == ["A", "B"]
    assert schedule.lam_lai() == "A"
    assert schedule.ds_lich == ["B"]
    assert schedule.hoan_tac() == "A"
    schedule.dat_lich("C")
    assert schedule.lam_lai() is None
    assert schedule.ds_lich == ["A", "B", "C"]


def test_lich_tu_choi_lich_trung_ma_khong_ghi_lich_su():
    schedule = LichSac()
    schedule.dat_lich("A")
    with pytest.raises(ValueError, match="Xe đã có lịch sạc"):
        schedule.dat_lich("A")
    assert schedule.hoan_tac() == "A"
    assert schedule.ds_lich == []


def test_tram_kiem_tra_pin_trung_bien_so_va_uu_tien_luan_phien():
    station = TramSac()
    assert station.xe_den("51k-001.01", "19") == ("uu_tien", "51K-001.01")
    assert station.xe_den("51k-002.02", "20") == ("thuong", "51K-002.02")
    with pytest.raises(ValueError, match="Xe đã có trong hàng chờ"):
        station.xe_den("51K-001.01", "50")

    station.xe_den("51K-003.03", "10")
    station.xe_den("51K-004.04", "10")
    assert [station.goi_xe() for _ in range(4)] == [
        "51K-001.01", "51K-003.03", "51K-004.04", "51K-002.02"
    ]
    assert station.so_xe_cho() == (0, 0)


@pytest.mark.parametrize("pin", ["-1", "101", "1.5", "bad", ""])
def test_tram_tu_choi_pin_khong_hop_le(pin):
    with pytest.raises(ValueError, match="Pin phải là số nguyên từ 0 đến 100"):
        TramSac().xe_den("51K-123.45", pin)


def test_tram_tu_choi_bien_so_khong_hop_le_va_cap_nhat_xe_vua_goi():
    station = TramSac()
    with pytest.raises(ValueError, match="Biển số không hợp lệ"):
        station.xe_den("51K123.45", "20")
    assert station.xe_den("51K-123.45", "80") == ("thuong", "51K-123.45")
    assert station.goi_xe() == "51K-123.45"
    assert list(station.gan_day) == ["51K-123.45"]
    assert station.roi_hang("51K-123.45") is False
    with pytest.raises(ValueError, match="Biển số không hợp lệ"):
        station.roi_hang("５１K-123.45")


@pytest.mark.parametrize("kwh", [-1, 1.5, True])
def test_tien_sac_tu_choi_kwh_khong_hop_le(kwh):
    with pytest.raises(ValueError, match="kWh phải là số nguyên không âm"):
        tien_sac(kwh)


def test_tien_sac_o_ranh_gioi_bac_gia():
    assert tien_sac(0) == 0
    assert tien_sac(10) == 35000
    assert tien_sac(11) == 39000


def test_bo_phien_xong_giu_thu_tu_va_khong_sua_danh_sach_goc():
    sessions = [
        {"trang_thai": "xong"},
        {"trang_thai": "dang_sac"},
        {"trang_thai": "xong"},
        {"trang_thai": "cho"},
    ]
    original = sessions.copy()
    assert bo_phien_xong(sessions) == [sessions[1], sessions[3]]
    assert sessions == original


def test_ai_bo_phien_xong_loi_khi_hai_phien_xong_lien_tiep():
    sessions = [{"trang_thai": "xong"}, {"trang_thai": "xong"}, {"trang_thai": "dang_sac"}]
    original = sessions.copy()
    expected = [original[2]]
    result = ai_bo_phien_xong(sessions)
    assert result != expected
    assert sessions != original


def test_do_hieu_nang_tra_du_lieu_moi_kich_thuoc():
    assert [dong[0] for dong in do_goi_het([0, 1, 3])] == [0, 1, 3]
    assert len(do_goi_het([1])[0]) == 4
