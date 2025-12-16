# test_diskon_advanced.py
import unittest
from diskon_service import DiskonCalculator

class TestDiskonLanjut(unittest.TestCase):
    """Test lanjutan untuk validasi float dan edge case."""

    def setUp(self):
        self.calc = DiskonCalculator()

    def test_diskon_float_dengan_assertAlmostEqual(self):
        """Tes 5: Diskon 33% dari 999 → harapan: 999 * (1 - 0.33) = 669.33."""
        hasil = self.calc.hitung_diskon(999, 33)
        # Gunakan assertAlmostEqual karena hasil float bisa ada rounding error
        self.assertAlmostEqual(hasil, 669.33, places=2)

    def test_edge_case_harga_awal_nol(self):
        """Tes 6: Harga awal 0 → hasil harus 0, meski ada diskon/PPN (stabilitas sistem)."""
        hasil = self.calc.hitung_diskon(0, 50)  # 50% diskon dari 0
        self.assertEqual(hasil, 0.0)

if __name__ == "__main__":
    unittest.main()