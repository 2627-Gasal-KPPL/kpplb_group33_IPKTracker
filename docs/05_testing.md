# Testing: IPKTrack

## Test Cases (Run 1)

| ID | Req | Input | Expected Result | Actual Result | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| T1 | R3 | `list` (saat data kosong) | Menampilkan pesan `"Belum ada mata kuliah. Gunakan perintah 'add-course' terlebih dahulu."` | Menampilkan pesan `"Belum ada mata kuliah. Gunakan perintah 'add-course' terlebih dahulu."` | Pass |
| T2 | R4 | `gpa` (saat data kosong) | Menampilkan pesan `"Belum ada data mata kuliah untuk menghitung IPK"` | Menampilkan pesan `"Belum ada data mata kuliah untuk menghitung IPK"` | Pass |
| T3 | R1 | `add-course 3 Jaringan Komputer` | Menampilkan `"Mata kuliah 1 ditambahkan: Jaringan Komputer (3 SKS)"` | Menampilkan `"Mata kuliah 1 ditambahkan: Jaringan Komputer (3 SKS)"` | Pass |
| T4 | R1 | `add-course -2 Pemrograman Web` | Menampilkan `"SKS tidak valid: masukkan angka bulat positif"` | Menampilkan `"SKS tidak valid: masukkan angka bulat positif"` | Pass |
| T5 | R1 | `add-course abc Sistem Operasi` | Menampilkan `"SKS tidak valid: masukkan angka bulat positif"` | Menampilkan `"SKS tidak valid: masukkan angka bulat positif"` | Pass |
| T6 | R1 | `add-course 3` | Menampilkan `"Nama mata kuliah tidak boleh kosong"` | Menampilkan `"Nama mata kuliah tidak boleh kosong"` | Pass |
| T7 | R2 | `add-score 1 ETS 85 40` | Menampilkan `"Komponen ETS (nilai: 85, bobot: 40%) ditambahkan ke Jaringan Komputer"` | Menampilkan `"Komponen ETS (nilai: 85, bobot: 40%) ditambahkan ke Jaringan Komputer"` | Pass |
| T8 | R2 | `add-score 1 EAS 90 60` | Menampilkan `"Komponen EAS (nilai: 90, bobot: 60%) ditambahkan ke Jaringan Komputer"` | Menampilkan `"Komponen EAS (nilai: 90, bobot: 60%) ditambahkan ke Jaringan Komputer"` | Pass |
| T9 | R2 | `add-score 1 Kuis 80 10` | Menampilkan `"Total bobot tidak boleh melebihi 100%"` | Menampilkan `"Total bobot tidak boleh melebihi 100%"` | Pass |
| T10 | R2 | `add-score 1 Tugas 120 10` | Menampilkan `"Nilai harus berupa angka antara 0 hingga 100"` | Menampilkan `"Nilai harus berupa angka antara 0 hingga 100"` | Pass |
| T11 | R2 | `add-score 99 ETS 80 30` | Menampilkan `"Mata kuliah tidak ditemukan"` | Menampilkan `"Mata kuliah tidak ditemukan"` | Pass |
| T12 | R3 | `list` | Menampilkan tabel berisi `Jaringan Komputer` (3 SKS, Bobot `100.0%`, Nilai `88.00`, Huruf `A`) | Menampilkan tabel berisi `Jaringan Komputer` (3 SKS, Bobot `100.0%`, Nilai `88.00`, Huruf `A`) | Pass |
| T13 | R4 | `gpa` | Menampilkan `"Total SKS: 3 \| Proyeksi IPK: 4.00"` | Menampilkan `"Total SKS: 3 \| Proyeksi IPK: 4.00"` | Pass |
| T14 | R6 | Tutup aplikasi (`Ctrl+C`), jalankan ulang `python src/ipktrack.py`, lalu ketik `list` | Data `Jaringan Komputer` otomatis dimuat dari `courses.json` dan tampil di tabel | Data `Jaringan Komputer` otomatis dimuat dari `courses.json` dan tampil di tabel | Pass |
| T15 | R5 | `delete abc` | Menampilkan `"Masukkan nomor mata kuliah yang valid"` | Menampilkan `"Masukkan nomor mata kuliah yang valid"` | Pass |
| T16 | R5 | `delete 99` | Menampilkan `"Mata kuliah tidak ditemukan"` | Menampilkan `"Mata kuliah tidak ditemukan"` | Pass |
| T17 | R5 | `delete 1` | Menampilkan `"Mata kuliah nomor 1 (Jaringan Komputer) berhasil dihapus"` | Menampilkan `"Mata kuliah nomor 1 (Jaringan Komputer) berhasil dihapus"` | Pass |

## Summary

Total 17 test cases telah dijalankan untuk memverifikasi seluruh kebutuhan (`R1`–`R6`), termasuk validasi input kosong, tipe data tidak sesuai, batas nilai/bobot, dan persistensi data JSON.

**Run 1: 17 Pass, 0 Fail.**

Aplikasi berjalan stabil tanpa mengalami crash.
