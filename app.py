PHI_DONG_GOI = 60000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def them_vao_gio(ma_mon, so_luong):
    if so_luong <= 0:
        return False
    for m in mon:
        if m["ma"] == ma_mon:
            so_luong_moi = gio_hang.get(ma_mon, 0) + so_luong
            if so_luong_moi > m["con_lai"]:
                return False
            gio_hang[ma_mon] = so_luong_moi
            return True
    return False

def xem_gio_hang():
    if not gio_hang:
        return 0
    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        for m in mon:
            if m["ma"] == ma_mon:
                thanh_tien = m["gia"] * so_luong
                print(f"{m['ten']} - SL: {so_luong} - Thành tiền: {thanh_tien}")
                tong_tien += thanh_tien
    return tong_tien

def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1
    tong_tien_mon = 0
    for ma_mon, so_luong in gio_hang.items():
        for m in mon:
            if m["ma"] == ma_mon:
                tong_tien_mon += m["gia"] * so_luong
    tong_phai_tra = tong_tien_mon + PHI_DONG_GOI
    if tien_khach_dua < tong_phai_tra:
        return -1
    for ma_mon, so_luong in gio_hang.items():
        for m in mon:
            if m["ma"] == ma_mon:
                m["con_lai"] -= so_luong
    gio_hang.clear()
    return tien_khach_dua - tong_phai_tra


if __name__ == "__main__":
    print("Đặt món căng tin")
    print("Thêm M01:", them_vao_gio("M01", 2))
    print("Tổng tiền hàng:", xem_gio_hang())
    print("Tiền thừa:", thanh_toan((50000)))