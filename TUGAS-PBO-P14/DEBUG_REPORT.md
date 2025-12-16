# DEBUG REPORT: Bug PPN Terhitung Dua Kali

## Langkah Debugging dengan pdb

1. Aktifkan `pdb.set_trace()` di method `hitung_diskon`.
2. Jalankan: `python diskon_service.py`
3. Gunakan perintah berikut di `(Pdb)`:

(Pdb) p harga_awal
1000.0

(Pdb) p persentase_diskon
0

(Pdb) n # eksekusi baris jumlah_diskon
(Pdb) p jumlah_diskon
0.0

(Pdb) n # eksekusi harga_setelah_diskon
(Pdb) p harga_setelah_diskon
1000.0

(Pdb) n # eksekusi ppn_1
(Pdb) p ppn_1
100.0

(Pdb) n # eksekusi ppn_2
(Pdb) p ppn_2
100.0 # ← BUG TERLIHAT: PPN dihitung dua kali!

(Pdb) n # eksekusi harga_akhir
(Pdb) p harga_akhir
1200.0 # ← HARUSNYA 1100.0 (1000 + 10%)

## Kesimpulan
Bug terjadi karena penambahan PPN 10% secara tidak sengaja — dan dihitung dua kali. Namun, sistem ini hanya dimaksudkan untuk menghitung **diskon**, bukan pajak.  
**Perbaikan akhir**: Hapus seluruh kode PPN, kembalikan ke logika diskon murni sesuai spesifikasi awal.