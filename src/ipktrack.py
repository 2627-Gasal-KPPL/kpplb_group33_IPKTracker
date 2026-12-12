import json
import math
import os

DATA_FILE = "courses.json"

# BAGIAN 1: STORAGE & INPUT DATA

def load_courses():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_courses(courses):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(courses, file, indent=2, ensure_ascii=False)


def add_course(courses, args):
    parts = args.strip().split(maxsplit=1)
    if not parts:
        print("SKS tidak valid: masukkan angka bulat positif")
        return

    sks_str = parts[0]
    try:
        sks = int(sks_str)
        if sks <= 0:
            print("SKS tidak valid: masukkan angka bulat positif")
            return
    except ValueError:
        print("SKS tidak valid: masukkan angka bulat positif")
        return

    if len(parts) < 2 or not parts[1].strip():
        print("Nama mata kuliah tidak boleh kosong")
        return

    course_name = parts[1].strip()
    courses.append({
        "name": course_name,
        "sks": sks,
        "scores": []
    })
    save_courses(courses)
    print(f"Mata kuliah {len(courses)} ditambahkan: {course_name} ({sks} SKS)")


def add_score(courses, args):
    parts = args.strip().split()
    if len(parts) < 4:
        print("Format salah. Gunakan: add-score <no_matkul> <komponen> <nilai> <bobot>")
        return

    course_no_str = parts[0]
    score_str = parts[-2]
    weight_str = parts[-1]
    component_name = " ".join(parts[1:-2]).strip()

    if not course_no_str.isdigit():
        print("Mata kuliah tidak ditemukan")
        return

    course_idx = int(course_no_str) - 1
    if not (0 <= course_idx < len(courses)):
        print("Mata kuliah tidak ditemukan")
        return

    if not component_name:
        print("Nama komponen penilaian tidak boleh kosong")
        return

    try:
        score = float(score_str)
        if not math.isfinite(score) or not (0.0 <= score <= 100.0):
            print("Nilai harus berupa angka antara 0 hingga 100")
            return
    except ValueError:
        print("Nilai harus berupa angka antara 0 hingga 100")
        return

    try:
        weight = float(weight_str)
        if not math.isfinite(weight) or weight <= 0.0:
            print("Total bobot tidak boleh melebihi 100%")
            return
    except ValueError:
        print("Total bobot tidak boleh melebihi 100%")
        return

    course = courses[course_idx]
    current_weight = sum(item["weight"] for item in course["scores"])
    if round(current_weight + weight, 6) > 100.0:
        print("Total bobot tidak boleh melebihi 100%")
        return

    course["scores"].append({
        "component": component_name,
        "score": score,
        "weight": weight
    })
    save_courses(courses)
    print(
        f"Komponen {component_name} (nilai: {score:g}, bobot: {weight:g}%) "
        f"ditambahkan ke {course['name']}"
    )


# BAGIAN 2: PLACEHOLDER FITUR LANJUTAN

def calculate_course_score(course):
    # TODO : Hitung akumulasi nilai terbobot mata kuliah
    return 0.0


def get_grade_info(score):
    # TODO : Konversi nilai angka ke huruf mutu dan indeks
    return "-", 0.0


def list_courses(courses):
    # TODO : Tampilkan daftar mata kuliah beserta nilai & huruf mutu
    print("[Info] Fitur 'list' sedang dalam tahap pengembangan.")


def calculate_gpa(courses):
    # TODO : Hitung total SKS dan proyeksi IPK semester
    print("[Info] Fitur 'gpa' sedang dalam tahap pengembangan.")


def delete_course(courses, args):
    # TODO : Hapus mata kuliah berdasarkan nomor urut
    print("[Info] Fitur 'delete' sedang dalam tahap pengembangan.")


# MENU & MAIN LOOP CLI

def print_help():
    print(
        "\nDaftar Perintah IPKTrack:\n"
        "  add-course <sks> <nama_matkul>                   Tambah mata kuliah baru\n"
        "  add-score <no_matkul> <komponen> <nilai> <bobot> Tambah nilai komponen\n"
        "  list                                             Lihat daftar mata kuliah & nilai\n"
        "  gpa                                              Hitung proyeksi IPK\n"
        "  delete <no_matkul>                               Hapus mata kuliah\n"
        "  help                                             Tampilkan bantuan\n"
        "  exit                                             Keluar dari aplikasi\n"
    )


def main():
    courses = load_courses()
    print("=== IPKTrack CLI ===")
    print("Ketik 'help' untuk melihat daftar perintah.")

    while True:
        try:
            raw_input = input("\n> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nSampai jumpa!")
            break

        if not raw_input:
            continue

        parts = raw_input.split(maxsplit=1)
        command = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""

        if command == "add-course":
            add_course(courses, args)
        elif command == "add-score":
            add_score(courses, args)
        elif command == "list":
            list_courses(courses)
        elif command == "gpa":
            calculate_gpa(courses)
        elif command == "delete":
            delete_course(courses, args)
        elif command == "help":
            print_help()
        elif command == "exit":
            print("Sampai jumpa!")
            break
        else:
            print("Perintah tidak dikenal. Ketik 'help' untuk melihat daftar perintah.")


if __name__ == "__main__":
    main()
