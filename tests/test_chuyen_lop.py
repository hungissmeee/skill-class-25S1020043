import copy
import unittest

import app


class TestChuyenLop(unittest.TestCase):
    def setUp(self):
        self.lop_goc = app.lop
        app.lop = [
            {"ma": "L01", "ten": "Lớp 1", "si_so": 2, "ds_sv": ["SV01"]},
            {"ma": "L02", "ten": "Lớp 2", "si_so": 3, "ds_sv": ["SV02"]},
            {"ma": "L03", "ten": "Lớp 3", "si_so": 1, "ds_sv": ["SV03"]},
        ]

    def tearDown(self):
        app.lop = self.lop_goc

    def test_chuyen_lop_thanh_cong(self):
        self.assertTrue(app.chuyen_lop("SV01", "L01", "L02"))
        self.assertEqual(app.lop[0]["ds_sv"], [])
        self.assertEqual(app.lop[1]["ds_sv"], ["SV02", "SV01"])

    def test_lop_cu_hoac_lop_moi_khong_ton_tai(self):
        truoc_khi_chuyen = copy.deepcopy(app.lop)
        self.assertFalse(app.chuyen_lop("SV01", "L99", "L02"))
        self.assertFalse(app.chuyen_lop("SV01", "L01", "L99"))
        self.assertEqual(app.lop, truoc_khi_chuyen)

    def test_sinh_vien_khong_co_trong_lop_cu(self):
        truoc_khi_chuyen = copy.deepcopy(app.lop)
        self.assertFalse(app.chuyen_lop("SV99", "L01", "L02"))
        self.assertEqual(app.lop, truoc_khi_chuyen)

    def test_lop_moi_da_day(self):
        truoc_khi_chuyen = copy.deepcopy(app.lop)
        self.assertFalse(app.chuyen_lop("SV01", "L01", "L03"))
        self.assertEqual(app.lop, truoc_khi_chuyen)

    def test_sinh_vien_da_co_trong_lop_moi(self):
        app.lop[1]["ds_sv"].append("SV01")
        truoc_khi_chuyen = copy.deepcopy(app.lop)
        self.assertFalse(app.chuyen_lop("SV01", "L01", "L02"))
        self.assertEqual(app.lop, truoc_khi_chuyen)


if __name__ == "__main__":
    unittest.main()
