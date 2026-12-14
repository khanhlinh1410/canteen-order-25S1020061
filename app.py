PHI_DONG_GOI = 2000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}

def them_vao_gio(ma_mon, so_luong):
    mon_tim_thay = None

    for item in mon:
        if item["ma"] == ma_mon:
            mon_tim_thay = item
            break

    if mon_tim_thay is None:
        return False

    if not isinstance(so_luong, int) or so_luong <= 0:
        return False

    so_luong_moi = gio_hang.get(ma_mon, 0) + so_luong

    if so_luong_moi > mon_tim_thay["con_lai"]:
        return False

    gio_hang[ma_mon] = so_luong_moi

    return True

def xem_gio_hang():
    pass

def thanh_toan(tien_khach_dua):
    pass

if __name__ == "__main__":
    print("Đặt món căng tin")