from conv import c_to_f, c_to_k, f_to_c


def test_c_to_f():
    assert c_to_f(100) == 212


def test_f_to_c():
    assert f_to_c(32) == 0


def test_c_to_k():
    assert c_to_k(0) == 273.15


def test_k_to_c():
    from conv import k_to_c
    assert k_to_c(273.15) == 0
