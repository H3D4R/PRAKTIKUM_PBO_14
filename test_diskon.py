import unittest
from diskon_service import DiskonCalculator


class TestDiskon(unittest.TestCase):

    def setUp(self):
        self.calc = DiskonCalculator()

    def test_diskon_10_persen(self):
        hasil = self.calc.hitung_diskon(1000, 10)
        self.assertEqual(hasil, 900)

    def test_diskon_0_persen(self):
        hasil = self.calc.hitung_diskon(500, 0)
        self.assertEqual(hasil, 500)

    def test_diskon_100_persen(self):
        hasil = self.calc.hitung_diskon(750, 100)
        self.assertEqual(hasil, 0)

    def test_input_negatif(self):
        with self.assertRaises(ValueError):
            self.calc.hitung_diskon(500, -5)


if __name__ == "__main__":
    unittest.main()
