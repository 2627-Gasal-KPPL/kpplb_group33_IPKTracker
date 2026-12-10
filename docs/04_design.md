# Design: IPKTrack

## Commands
| Command | Deskripsi | Contoh |
| :--- | :--- | :--- |
| `add-course <sks> <nama_matkul>` | Menambahkan mata kuliah baru beserta jumlah SKS | `add-course 3 Jaringan Komputer` |
| `add-score <no_matkul> <komponen> <nilai> <bobot>` | Menambahkan nilai komponen (0–100) dan bobot (%) ke mata kuliah | `add-score 1 ETS 85 30` |
| `list` | Menampilkan semua mata kuliah, total nilai sementara, dan huruf mutu | `list` |
| `gpa` | Menghitung dan menampilkan total SKS serta proyeksi IPK | `gpa` |
| `delete <no_matkul>` | Menghapus mata kuliah berdasarkan nomor urut | `delete 1` |
| `help` | Menampilkan panduan daftar perintah yang tersedia | `help` |
| `exit` | Keluar dari aplikasi | `exit` |

## Data Storage
Data mata kuliah dan komponen penilaian disimpan secara persisten dalam file `courses.json` menggunakan format *list of objects*:

```json
[
  {
    "name": "Jaringan Komputer",
    "sks": 3,
    "scores": [
      {
        "component": "Tugas",
        "score": 90.0,
        "weight": 20.0
      },
      {
        "component": "ETS",
        "score": 85.0,
        "weight": 30.0
      }
    ]
  }
]
```

## Logika Konversi Nilai & IPK
Total nilai angka mata kuliah dihitung dari akumulasi \sum (\text{nilai} \times \frac{\text{bobot}}{100}), lalu dikonversi ke huruf mutu dan indeks prestasi:

| Rentang Nilai Angka | Huruf Mutu | Indeks |
| :--- | :--- | :--- |
| 86.00 - 100.00 | `A` | 4.0 |
| 76.00 - 85.99 | `AB` | 3.5 |
| 66.00 - 75.99 | `B` | 3.0 |
| 61.00 - 65.99 | `BC` | 2.5 |
| 56.00 - 60.99 | `C` | 2.0 |
| 41.00 - 55.99 | `D` | 1.0 |
| 0.00 - 40.99 | `E` | 0.0 |

Proyeksi IPK dihitung menggunakan rumus:
$$\text{IPK} = \frac{\sum (\text{Indeks Mata Kuliah} \times \text{SKS})}{\sum \text{SKS}}$$

## Code Structure
Seluruh logika program diimplementasikan dalam 1 file `src/ipktrack.py` yang dipecah ke beberapa fungsi utama dan dipetakan ke ID requirement:

| Tugas / Tanggung Jawab | Fungsi | Requirement |
| :--- | :--- | :--- |
| Memuat data dari `courses.json` saat aplikasi mulai | `load_courses()` | R6 |
| Menyimpan perubahan data ke `courses.json` | `save_courses()` | R6 |
| Menambah mata kuliah baru dan validasi SKS | `add_course()` | R1, R6 |
| Menambah komponen nilai serta validasi rentang nilai dan total bobot | `add_score()` | R2, R6 |
| Menghitung total nilai terbobot pada satu mata kuliah | `calculate_course_score()` | R3, R4 |
| Mengonversi nilai angka ke huruf mutu dan indeks | `get_grade_info()` | R3, R4 |
| Menampilkan tabel daftar mata kuliah | `list_courses()` | R3 |
| Menghitung dan menampilkan proyeksi IPK keseluruhan | `calculate_gpa()` | R4 |
| Menghapus mata kuliah berdasarkan nomor urut | `delete_course()` | R5, R6 |
| Mengatur alur input perintah CLI utama | `main()` | R1–R6 |
