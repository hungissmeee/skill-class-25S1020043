import contextlib
import io
import unittest

import app


class TestXemLop(unittest.TestCase):
    def setUp(self):
        self.lop_goc = app.lop
        app.lop = [
            {"ma": "L01", "ten": "Lớp 1", "si_so": 2, "ds_sv": ["SV01"]},
            {"ma": "L02", "ten": "Lớp 2", "si_so": 3, "ds_sv": ["SV02", "SV03"]},
        ]

    def tearDown(self):
        app.lop = self.lop_goc

    def test_in_thong_tin_va_tinh_tong_hoc_phi(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            tong_hoc_phi = app.xem_lop()

        noi_dung = output.getvalue()
        self.assertIn("L01", noi_dung)
        self.assertIn("Lớp 1", noi_dung)
        self.assertIn("Số sinh viên: 1/2", noi_dung)
        self.assertIn("L02", noi_dung)
        self.assertIn("Số sinh viên: 2/3", noi_dung)
        self.assertEqual(tong_hoc_phi, 3 * app.HOC_PHI)

    def test_danh_sach_lop_chua_co_sinh_vien(self):
        for item in app.lop:
            item["ds_sv"] = []

        with contextlib.redirect_stdout(io.StringIO()):
            tong_hoc_phi = app.xem_lop()

        self.assertEqual(tong_hoc_phi, 0)


if __name__ == "__main__":
    unittest.main()
