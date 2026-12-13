# IPKTrack

Aplikasi CLI (Command Line Interface) berbasis terminal untuk mencatat komponen penilaian mata kuliah dan menghitung proyeksi IPK semester secara otomatis.

## Anggota Kelompok
* Muhammad Hanif Musyafa (NRP: 5025251093)
* Muhammad Rayza Buftiem (NRP: 5025251262)

## Prasyarat & Cara Menjalankan
Membutuhkan **Python 3.8** atau lebih baru (tidak memerlukan instalasi *library* eksternal).

Jalankan perintah berikut dari direktori *root* repository:
```bash
python src/ipktrack.py
```

Data mata kuliah dan nilai akan otomatis tersimpan ke dalam file `courses.json`. Tekan `Ctrl + C` kapan saja untuk keluar dari aplikasi.

## Daftar Perintah
| Perintah | Fungsi |
| :--- | :--- |
| `add-course <sks> <nama_matkul>` | Menambahkan mata kuliah baru beserta jumlah SKS |
| `add-score <no_matkul> <komponen> <nilai> <bobot>` | Menambahkan nilai komponen (0–100) dan bobot (%) |
| `list` | Menampilkan daftar mata kuliah, total nilai, dan huruf mutu |
| `gpa` | Menghitung total SKS dan proyeksi IPK keseluruhan |
| `delete <no_matkul>` | Menghapus mata kuliah berdasarkan nomor urut |
| `help` | Menampilkan daftar perintah yang tersedia |

## Contoh Penggunaan
```bash
=== IPKTrack CLI ===
Ketik 'help' untuk melihat daftar perintah.

> add-course 3 Jaringan Komputer
Mata kuliah 1 ditambahkan: Jaringan Komputer (3 SKS)

> add-score 1 ETS 85 40
Komponen ETS (nilai: 85, bobot: 40%) ditambahkan ke Jaringan Komputer

> add-score 1 EAS 90 60
Komponen EAS (nilai: 90, bobot: 60%) ditambahkan ke Jaringan Komputer

> list

No. | Mata Kuliah               | SKS | Bobot Terisi | Nilai  | Huruf
-----------------------------------------------------------------------
1   | Jaringan Komputer         | 3   |      100.0% |  88.00 | A    
-----------------------------------------------------------------------
Total Mata Kuliah: 1 | Total SKS: 3

> gpa
Total SKS: 3 | Proyeksi IPK: 4.00

> delete 99
Mata kuliah tidak ditemukan
```
