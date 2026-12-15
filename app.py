MUC_PHAT = 4000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]


def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is not None:
                return False
            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True
    return False


def xem_dang_muon():
    so_luong = 0
    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            print(
                f"Mã: {tb['ma']} | Tên: {tb['ten']} | "
                f"Người mượn: {tb['nguoi_muon']} | Số ngày mượn: {tb['so_ngay']}"
            )
            so_luong += 1
    return so_luong


def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                return -1
            so_ngay_muon = tb["so_ngay"]
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0
            if so_ngay_giu > so_ngay_muon:
                return (so_ngay_giu - so_ngay_muon) * MUC_PHAT
            return 0
    return -1


if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")