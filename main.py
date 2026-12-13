from datetime import datetime
import random

tugas = []

def is_unique_id(task_id):
    for item in tugas:
        if item["task_id"] == task_id:
            return False
    return True

def generate_id():
    while True:
        new_id = "PR" + str(random.randint(100, 999))
        if is_unique_id(new_id):
            return new_id

def view_data(pause=True):
    if len(tugas) == 0:
        print("No data.")
    else:
        print(f"\n=== Daftar Tugas PrioritasIn (Total: {len(tugas)}) ===")
        tugas_sorted = sorted(tugas, key=lambda item: item["deadline"])
        for idx, item in enumerate(tugas_sorted, start=1):
            print(f"Data {idx}")
            print(f"ID: {item['task_id']}")
            print(f"Mata Kuliah: {item['matkul']}")
            print(f"Nama Tugas: {item['nama_tugas']}")
            print(f"Deadline: {item['deadline']}")
            print()
        input("Press ENTER to continue.")

def insert_data():
    print("\n=== Insert Tugas Baru ===")

    while True:
        matkul = input("Input Mata Kuliah: ").strip()
        if matkul != "":
            break
        print("Mata Kuliah tidak boleh kosong!")

    while True:
        nama_tugas = input("Input Nama Tugas: ").strip()
        if nama_tugas != "":
            break
        print("Nama tugas tidak boleh kosong!")

    while True:
        deadline = input("Input Deadline [DD-MM-YYYY]: ").strip()
        try:
            datetime.strptime(deadline, "%d-%m-%Y")
            break
        except ValueError:
            print("Format deadline salah! Gunakan format DD-MM-YYYY (contoh: 20-12-2026).")

    task_id = generate_id()
    item = {
        "task_id": task_id,
        "matkul": matkul,
        "nama_tugas": nama_tugas,
        "deadline": deadline
    }

    tugas.append(item)
    print(f"Success insert new task! (ID: {task_id})")
    input("Press ENTER to continue.")

def update_data():
    if len(tugas) == 0:
        print("No data.")
        input("Press ENTER to continue.")
        return

    view_data(pause=False)
    task_id = input("Input Task ID yang ingin diupdate: ").strip().upper()

    for idx, item in enumerate(tugas):
        if item["task_id"] == task_id:
            while True:
                matkul = input("Input Mata Kuliah baru: ").strip()
                if matkul != "":
                    break
                print("Mata Kuliah tidak boleh kosong!")

            while True:
                nama_tugas = input("Input Nama Tugas baru: ").strip()
                if nama_tugas !="":
                    break
                print("Nama tugas tidak boleh kosong!")

            while True:
                deadline = input("Input Deadline baru [DD-MM-YYYY]: ").strip()
                try:
                    datetime.strptime(deadline, "%d-%m-%Y")
                    break
                except ValueError:
                    print("Format deadline salah! Gunakan format DD-MM-YYYY.")

            tugas[idx]["matkul"] = matkul
            tugas[idx]["nama_tugas"] = nama_tugas
            tugas[idx]["deadline"] = deadline
            print("Successfully update data!")
            input("Press ENTER to continue.")
            return

    print("ID not found.")
    input("Press ENTER to continue.")

def delete_data():
    if len(tugas) == 0:
        print("No data.")
        input("Press ENTER to continue.")
        return

    view_data(pause=False)
    task_id = input("Input Task ID yang ingin dihapus: ").strip().upper()

    for idx, item in enumerate(tugas):
        if item["task_id"] == task_id:
            confirm = input("Confirm to delete? [Y/N]: ").strip().upper()
            if confirm in ["YES", "Y"]:
                tugas.pop(idx)
                print("Data deleted!")
            else:
                print("Delete canceled.")
            input("Press ENTER to continue.")
            return

    print("ID not found.")
    input("Press ENTER to continue.")

def main():
    while True:
        print("\n=== PrioritasIn ===")
        print("1. Lihat Tugas")
        print("2. Masukkan Tugas Baru")
        print("3. Perbarui Tugas")
        print("4. Hapus Tugas")
        print("5. Simpan dan Keluar")
        choice = input("Input choice: ").strip()

        match choice:
            case "1":
                view_data()
            case "2":
                insert_data()
            case "3":
                update_data()
            case "4":
                delete_data()
            case "5":
                save_file()
                print("Thank You.")
                break
            case _:
                print("Invalid Input.")

if __name__ == "__main__":
    main()
