# DEBUG REPORT – Bug PPN 10%

## Langkah Debugging

1. Menambahkan breakpoint menggunakan pdb.set_trace() di method hitung_diskon
2. Menjalankan program dan menelusuri eksekusi dengan perintah `n`
3. Menggunakan `p harga_setelah_diskon` → nilai sudah benar
4. Menggunakan `p ppn` → PPN = 10% dari harga
5. Menemukan bahwa variabel `ppn` ditambahkan dua kali ke harga akhir

## Kesimpulan

Bug terjadi karena perhitungan PPN 10% dilakukan dua kali sehingga harga akhir
menjadi lebih besar dari seharusnya.
