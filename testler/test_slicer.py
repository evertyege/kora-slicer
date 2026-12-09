import math
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK))
sys.path.insert(0, str(KOK / "testler"))
sys.path.insert(0, str(KOK / "araclar"))

import derle as derle_modul  # noqa: E402
import gcode_onizle  # noqa: E402
import model_uret  # noqa: E402


def kora_var():
    try:
        derle_modul.kora_yolu()
        return True
    except SystemExit:
        return False


@unittest.skipUnless(kora_var() and __import__("shutil").which("gcc"), "Kora derleyicisi veya gcc bulunamadı")
class SlicerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dizin = Path(cls.tmp.name)
        cls.exe = derle_modul.derle(cls.dizin / ("ks.exe" if os.name == "nt" else "ks"))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def dilimle(self, ucgenler, ad, binary=False, *ayarlar):
        stl = self.dizin / (ad + ".stl")
        (model_uret.binary_yaz if binary else model_uret.ascii_yaz)(stl, ucgenler)
        cikti = self.dizin / (ad + ".gcode")
        r = subprocess.run([str(self.exe), str(stl), str(cikti), *ayarlar], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return gcode_onizle.oku(cikti)

    def test_kup_ascii(self):
        katmanlar, e, yol, sinir = self.dilimle(model_uret.kup(20), "kup", False, "etek=0")
        self.assertEqual(len(katmanlar), 100)
        # yatak ortasına yerleşir, dış çeper yarım çizgi genişliği içeride
        self.assertAlmostEqual(sinir[0], 80.21, places=1)
        self.assertAlmostEqual(sinir[2], 99.79, places=1)
        self.assertGreater(e, 500)

    def test_kup_binary_ascii_ile_ayni(self):
        _, e1, _, s1 = self.dilimle(model_uret.kup(20), "kup_a")
        _, e2, _, s2 = self.dilimle(model_uret.kup(20), "kup_b", True)
        self.assertAlmostEqual(e1, e2, places=1)
        self.assertEqual([round(v, 2) for v in s1], [round(v, 2) for v in s2])

    def test_tup_deligi_korunur(self):
        katmanlar, _, _, sinir = self.dilimle(model_uret.tup(), "tup")
        # delik içine hiç ekstrüzyon olmamalı: merkeze 6 mm'den yakın nokta yok
        for k in (0, 20, 59):
            for x1, y1, x2, y2 in katmanlar[k]:
                self.assertGreater(math.hypot(x1 - 90, y1 - 90), 7.0)
                self.assertGreater(math.hypot(x2 - 90, y2 - 90), 7.0)

    def test_l_sekli_ic_bukey(self):
        katmanlar, _, _, _ = self.dilimle(model_uret.l_sekli(), "l")
        # L'nin boşluğu: x>85.1 ve y>85.1 bölgesine (merkezlenmiş koordinatlarda) ekstrüzyon olmamalı
        for x1, y1, x2, y2 in katmanlar[10]:
            self.assertFalse(x1 > 85.5 and y1 > 85.5)

    def test_dolu_hacim_makul(self):
        # %100 dolgu ile ekstrüzyon hacmi model hacmine yakın olmalı (±%12)
        tris = model_uret.kup(20)
        _, e, _, _ = self.dilimle(tris, "dolu", False, "dolgu=100")
        hacim_filament = e * math.pi * (1.75 / 2) ** 2
        self.assertLess(abs(hacim_filament - 8000.0) / 8000.0, 0.12)

    def test_hatali_girdi(self):
        r = subprocess.run([str(self.exe), str(self.dizin / "yok.stl")], capture_output=True, text=True, encoding="utf-8")
        self.assertNotEqual(r.returncode, 0)

    def test_etek_ve_kenar_ilk_katmanda(self):
        # 20 mm küp (80..100). etek=1 (4mm uzakta -> 76..104) ve kenar=3 basılmalı,
        # ancak 2. katmanda (k=1) sadece 80..100 içinde kalmalı.
        katmanlar, _, _, _ = self.dilimle(model_uret.kup(20), "etek_kenar", False, "etek=1", "etek_mesafe=4.0", "kenar=3")
        k0_xs = [x for seg in katmanlar[0] for x in (seg[0], seg[2])]
        k1_xs = [x for seg in katmanlar[1] for x in (seg[0], seg[2])]
        self.assertLess(min(k0_xs), 77.0)
        self.assertGreater(max(k0_xs), 103.0)
        self.assertGreater(min(k1_xs), 79.9)
        self.assertLess(max(k1_xs), 100.1)

    def test_bambu_3mf_paketleme(self):
        import hashlib
        import zipfile
        sys.path.insert(0, str(KOK / "araclar"))
        import bambu_3mf

        gc = self.dizin / "ornek.gcode"
        gc.write_text("G28\nG1 X10 Y10 E1.0\n", encoding="utf-8")
        out_3mf = self.dizin / "ornek.gcode.3mf"
        bambu_3mf.package_3mf(gc, out_3mf)

        self.assertTrue(out_3mf.exists())
        with zipfile.ZipFile(out_3mf, "r") as zf:
            names = set(zf.namelist())
            self.assertIn("Metadata/plate_1.gcode", names)
            self.assertIn("Metadata/plate_1.gcode.md5", names)
            self.assertIn("Metadata/slice_info.config", names)
            md5 = zf.read("Metadata/plate_1.gcode.md5").decode("utf-8")
            self.assertEqual(md5, hashlib.md5(gc.read_bytes()).hexdigest())


if __name__ == "__main__":
    unittest.main()
