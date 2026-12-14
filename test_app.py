import app


def setup_function():
    app.gio_hang.clear()

    app.mon[0]["con_lai"] = 10
    app.mon[1]["con_lai"] = 5
    app.mon[2]["con_lai"] = 20


def test_them_mon_thanh_cong():
    assert app.them_vao_gio("M01", 2) is True
    assert app.gio_hang == {"M01": 2}


def test_them_mon_khong_ton_tai():
    assert app.them_vao_gio("M99", 1) is False
    assert app.gio_hang == {}


def test_them_mon_vuot_ton_kho():
    assert app.them_vao_gio("M02", 6) is False
    assert app.gio_hang == {}


def test_xem_gio_hang_rong():
    assert app.xem_gio_hang() == 0


def test_xem_gio_hang_co_mon():
    app.them_vao_gio("M01", 2)
    assert app.xem_gio_hang() == 30000


def test_thanh_toan_thieu_tien():
    app.them_vao_gio("M01", 2)

    assert app.thanh_toan(10000) == -1
    assert app.gio_hang == {"M01": 2}
    assert app.mon[0]["con_lai"] == 10


def test_thanh_toan_thanh_cong():
    app.them_vao_gio("M01", 2)

    assert app.thanh_toan(40000) == 8000
    assert app.gio_hang == {}
    assert app.mon[0]["con_lai"] == 8