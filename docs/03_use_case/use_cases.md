# Use Cases: IPKTrack

## UC1: Add Course
**Actor:** User  
**Requirement:** R1, R6  
**Main steps:**
1. Pengguna mengetik perintah `add-course <sks> <nama_matkul>`
2. Aplikasi memvalidasi input SKS dan menyimpan mata kuliah baru ke `courses.json`
3. Aplikasi menampilkan `"Mata kuliah <n> ditambahkan: <nama_matkul> (<sks> SKS)"`

**Wrong input:**
- SKS bukan bilangan bulat positif (misalnya `0`, `-2`, atau `abc`): aplikasi menampilkan `"SKS tidak valid: masukkan angka bulat positif"`
- Nama mata kuliah kosong: aplikasi menampilkan `"Nama mata kuliah tidak boleh kosong"`

## UC2: Add Component Score
**Actor:** User  
**Requirement:** R2, R6  
**Main steps:**
1. Pengguna mengetik perintah `add-score <no_matkul> <nama_komponen> <nilai> <bobot>`
2. Aplikasi memvalidasi nomor mata kuliah, memastikan nilai berada di rentang 0–100, dan memastikan total bobot mata kuliah tersebut tidak melebihi 100%
3. Aplikasi menyimpan komponen nilai dan menampilkan `"Komponen <nama_komponen> (nilai: <nilai>, bobot: <bobot>%) ditambahkan ke <nama_matkul>"`

**Wrong input:**
- Nomor mata kuliah tidak ditemukan atau bukan angka: aplikasi menampilkan `"Mata kuliah tidak ditemukan"`
- Nilai di luar rentang 0–100 atau bukan angka: aplikasi menampilkan `"Nilai harus berupa angka antara 0 hingga 100"`
- Bobot tidak valid ($\le 0$) atau total bobot melebihi 100%: aplikasi menampilkan `"Total bobot tidak boleh melebihi 100%"`

## UC3: List Courses
**Actor:** User  
**Requirement:** R3  
**Main steps:**
1. Pengguna mengetik perintah `list`
2. Aplikasi menghitung total nilai terbobot pada tiap mata kuliah dan mengonversinya ke huruf mutu (`A`, `AB`, `B`, `BC`, `C`, `D`, `E`)
3. Aplikasi menampilkan daftar semua mata kuliah beserta nomor urut, nama, SKS, total nilai, dan huruf mutunya

**Wrong input:**
- Belum ada mata kuliah yang tersimpan: aplikasi menampilkan `"Belum ada mata kuliah. Gunakan perintah 'add-course' terlebih dahulu."`

## UC4: Calculate GPA
**Actor:** User  
**Requirement:** R4  
**Main steps:**
1. Pengguna mengetik perintah `gpa`
2. Aplikasi menghitung total bobot indeks dikali SKS dibagi total seluruh SKS
3. Aplikasi menampilkan `"Total SKS: <total_sks> | Proyeksi IPK: <ipk>"`

**Wrong input:**
- Belum ada mata kuliah yang tersimpan: aplikasi menampilkan `"Belum ada data mata kuliah untuk menghitung IPK"`

## UC5: Delete Course
**Actor:** User  
**Requirement:** R5, R6  
**Main steps:**
1. Pengguna mengetik perintah `delete <no_matkul>`
2. Aplikasi menghapus mata kuliah terpilih dan memperbarui `courses.json`
3. Aplikasi menampilkan `"Mata kuliah nomor <n> berhasil dihapus"`

**Wrong input:**
- Nomor mata kuliah tidak ditemukan: aplikasi menampilkan `"Mata kuliah tidak ditemukan"`
- Input bukan angka: aplikasi menampilkan `"Masukkan nomor mata kuliah yang valid"`
