import unittest

import app


class TestDangKy(unittest.TestCase):
    def setUp(self):
        self.lop_goc = app.lop
        app.lop = [
            {"ma": "L01", "ten": "Lớp 1", "si_so": 2, "ds_sv": ["SV01"]},
            {"ma": "L02", "ten": "Lớp 2", "si_so": 1, "ds_sv": ["SV02"]},
        ]

    def tearDown(self):
        app.lop = self.lop_goc

    def test_dang_ky_thanh_cong(self):
        self.assertTrue(app.dang_ky("L01", "SV03"))
        self.assertEqual(app.lop[0]["ds_sv"], ["SV01", "SV03"])

    def test_ma_lop_khong_ton_tai(self):
        self.assertFalse(app.dang_ky("L99", "SV03"))

    def test_lop_da_day(self):
        self.assertFalse(app.dang_ky("L02", "SV03"))
        self.assertEqual(app.lop[1]["ds_sv"], ["SV02"])

    def test_sinh_vien_da_co_trong_lop(self):
        self.assertFalse(app.dang_ky("L01", "SV01"))
        self.assertEqual(app.lop[0]["ds_sv"], ["SV01"])


if __name__ == "__main__":
    unittest.main()
