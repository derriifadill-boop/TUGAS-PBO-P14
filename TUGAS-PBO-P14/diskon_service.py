# diskon_service.py
class DiskonCalculator:
    """Menghitung harga akhir setelah diskon."""

    def hitung_diskon(self, harga_awal: float, persentase_diskon: int) -> float:
        # Hitung diskon dengan benar: bagi 100
        jumlah_diskon = harga_awal * persentase_diskon / 100
        harga_akhir = harga_awal - jumlah_diskon
        return harga_akhir


# --- UJI COBA (Opsional) ---
if __name__ == "__main__":
    calc = DiskonCalculator()
    hasil = calc.hitung_diskon(1000, 10)
    print(f"1000 - 10% = {hasil}")  # Output: 900.0
    hasil2 = calc.hitung_diskon(999, 33)
    print(f"999 - 33% = {hasil2:.2f}")  # Output: 669.33