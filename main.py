import random
import time
from datetime import datetime

# tuple untuk validasi pilihan tetap
DIFFICULTY_LIST = (1, 2, 3, 4, 5)
JENIS_LIST = ('Individu', 'Kelompok')
tasks = []

# ==========================================
# MENU UTAMA (DITARUH PALING ATAS)
# ==========================================
def main():
    global tasks
    tasks = read_file()
    check_reminder()

    while True:
        print('\n=== PRIORITASIN ===')
        print('0. Save & Exit')
        print('1. View Tasks (Prioritized)')
        print('2. Insert Task')
        print('3. Edit / Update Task')
        print('4. Delete Task')
        print('5. Search Task')
        print('6. Check Reminder')
        print('7. Compare Sort Speed (LO4)')
        choice = input('Choose an option: ').strip()

        if choice == '1':
            print_tasks(tasks)
        elif choice == '2':
            insert_task()
        elif choice == '3':
            update_task()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            search_task()
        elif choice == '6':
            check_reminder()
        elif choice == '7':
            compare_sort()
        elif choice == '0':
            save_file()
            print('Saved. Bye!')
            break
        else:
            print('Invalid')


# ==========================================
# 1. INPUT FROM FILE (data.txt)
# ==========================================
def read_file():
    loaded_tasks = []
    try:
        with open('data.txt', 'r') as file:
            for line in file:
                data = line.strip().split('#')
                if len(data) == 9:
                    try:
                        new_score = calculate_score(data[4], data[5], data[6], data[3], data[7])
                        task = {
                            'code': data[0],
                            'name': data[1],
                            'matkul': data[2],
                            'deadline': data[3],
                            'bobot': int(data[4]),
                            'difficulty': int(data[5]),
                            'jenis': data[6],
                            'status': data[7],
                            'score': new_score
                        }
                        loaded_tasks.append(task)
                    except ValueError:
                        continue
    except FileNotFoundError:
        print('File data.txt belum ada, mulai dari data kosong')

    # otomatis urutkan saat file dibaca
    return merge_sort(loaded_tasks)


# ==========================================
# 2. VIEW DATA
# ==========================================
def print_tasks(task_list):
    if len(task_list) == 0:
        print('No tasks available')
        return

    # pakai set untuk list mata kuliah unik
    matkul_unik = set()
    for t in task_list:
        matkul_unik.add(t['matkul'])

    print('Mata Kuliah:', ', '.join(sorted(matkul_unik)))
    print('-' * 85)
    for i, task in enumerate(task_list, start=1):
        days = get_days_left(task['deadline'])
        if task['status'] == 'Selesai':
            ket = 'Done'
        elif days < 0:
            ket = f'Telat {abs(days)} hari'
        elif days == 0:
            ket = 'Hari ini!'
        else:
            ket = f'H-{days}'

        print(
            f"{i}. {task['code']} | {task['name']} | {task['matkul']} | "
            f"{task['deadline']} ({ket}) | Bobot: {task['bobot']}% | "
            f"Diff: {task['difficulty']} | {task['jenis']} | Skor: {task['score']} | {task['status']}"
        )


# ==========================================
# 3. INSERT DATA
# ==========================================
def insert_task():
    global tasks

    while True:
        name = input('Task name [3-30 chars]: ').strip()
        if 3 <= len(name) <= 30 and '#' not in name:
            break
        print('Name must be 3-30 chars and no #')

    while True:
        matkul = input('Mata kuliah [2-25 chars]: ').strip()
        if 2 <= len(matkul) <= 25 and '#' not in matkul:
            break
        print('Matkul invalid')

    while True:
        deadline = input('Deadline [YYYY-MM-DD]: ').strip()
        try:
            datetime.strptime(deadline, '%Y-%m-%d')
            break
        except ValueError:
            print('Format tanggal salah, harus YYYY-MM-DD')

    while True:
        bobot = input('Bobot nilai [1-100]: ').strip()
        if bobot.isdecimal() and 1 <= int(bobot) <= 100:
            bobot = int(bobot)
            break
        print('Bobot must be 1-100')

    while True:
        difficulty = input('Difficulty [1-5]: ').strip()
        if difficulty.isdecimal() and int(difficulty) in DIFFICULTY_LIST:
            difficulty = int(difficulty)
            break
        print('Difficulty must be 1-5')

    while True:
        jenis = input('Jenis [Individu | Kelompok]: ').strip()
        if jenis in JENIS_LIST:
            break
        print('Jenis must be Individu or Kelompok')

    # generate random code TS + 3 digit
    d1 = random.randint(0, 9)
    d2 = random.randint(0, 9)
    d3 = random.randint(0, 9)
    code = 'TS' + str(d1) + str(d2) + str(d3)

    status = 'Belum'
    score = calculate_score(bobot, difficulty, jenis, deadline, status)

    task = {
        'code': code,
        'name': name,
        'matkul': matkul,
        'deadline': deadline,
        'bobot': bobot,
        'difficulty': difficulty,
        'jenis': jenis,
        'status': status,
        'score': score
    }
    tasks.append(task)

    # auto sort & auto save setiap selesai insert
    tasks = merge_sort(tasks)
    save_file()
    print(f'Task {code} added! Skor prioritas: {score}')


# ==========================================
# 4. OUTPUT TO FILE (data.txt)
# ==========================================
def save_file():
    try:
        with open('data.txt', 'w') as file:
            for task in tasks:
                file.write(
                    f"{task['code']}#{task['name']}#{task['matkul']}#{task['deadline']}#"
                    f"{task['bobot']}#{task['difficulty']}#{task['jenis']}#{task['status']}#{task['score']}\n"
                )
    except IOError:
        print('Gagal menyimpan ke data.txt')


# ==========================================
# 5. DELETE DATA
# ==========================================
def delete_task():
    print_tasks(tasks)
    if len(tasks) == 0:
        return

    code = input('Enter code to delete: ').strip().upper()
    if not code.startswith('TS'):
        print('Invalid code')
        return

    index = -1
    for i, task in enumerate(tasks):
        if task['code'] == code:
            index = i
            break

    if index == -1:
        print('Not Found')
        return

    tasks.pop(index)
    save_file()
    print('Task deleted!')


# ==========================================
# 6. SORT BY PRIORITY SCORE (AUTO-SORT & COMPARE)
# ==========================================
def get_days_left(deadline_str):
    tgl_dl = datetime.strptime(deadline_str, '%Y-%m-%d').date()
    tgl_now = datetime.now().date()
    return (tgl_dl - tgl_now).days


def calculate_score(bobot, difficulty, jenis, deadline, status):
    if status == 'Selesai':
        return 0.0

    days_left = get_days_left(deadline)
    if days_left <= 1:
        divider = 1
    else:
        divider = days_left

    score = ((int(bobot) * 0.5) + (int(difficulty) * 10)) / divider

    if jenis == 'Kelompok':
        score = score + 5

    return round(score, 2)


def merge_sort(task_list):
    if len(task_list) <= 1:
        return task_list

    mid = len(task_list) // 2
    left = merge_sort(task_list[:mid])
    right = merge_sort(task_list[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if float(left[i]['score']) >= float(right[j]['score']):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def selection_sort(task_list):
    data = task_list.copy()
    n = len(data)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if float(data[j]['score']) > float(data[max_idx]['score']):
                max_idx = j
        data[i], data[max_idx] = data[max_idx], data[i]
    return data


def compare_sort():
    if len(tasks) < 2:
        print('Minimal 2 tugas untuk tes kecepatan sort')
        return

    t1 = time.perf_counter()
    merge_sort(tasks)
    waktu_merge = (time.perf_counter() - t1) * 1000

    t2 = time.perf_counter()
    selection_sort(tasks)
    waktu_sel = (time.perf_counter() - t2) * 1000

    print(f'Merge Sort     : {waktu_merge:.6f} ms')
    print(f'Selection Sort : {waktu_sel:.6f} ms')


# ==========================================
# 7. SEARCH BY NAME / MATKUL
# ==========================================
def search_task():
    keyword = input('Search task name or matkul: ').strip().lower()
    found = []
    for task in tasks:
        if keyword in task['name'].lower() or keyword in task['matkul'].lower():
            found.append(task)

    print_tasks(found)


# ==========================================
# 8. UPDATE / EDIT DATA
# ==========================================
def update_task():
    global tasks
    print_tasks(tasks)
    if len(tasks) == 0:
        return

    code = input('Enter code to edit: ').strip().upper()
    if not code.startswith('TS'):
        print('Invalid code')
        return

    index = -1
    for i, task in enumerate(tasks):
        if task['code'] == code:
            index = i
            break

    if index == -1:
        print('Task not found')
        return

    print('1. Tandai Selesai / Belum')
    print('2. Ubah Deadline')
    print('3. Ubah Bobot & Difficulty')
    sub = input('Choose edit option: ').strip()

    if sub == '1':
        if tasks[index]['status'] == 'Belum':
            tasks[index]['status'] = 'Selesai'
        else:
            tasks[index]['status'] = 'Belum'
    elif sub == '2':
        while True:
            new_dl = input('New Deadline [YYYY-MM-DD]: ').strip()
            try:
                datetime.strptime(new_dl, '%Y-%m-%d')
                tasks[index]['deadline'] = new_dl
                break
            except ValueError:
                print('Format tanggal salah')
    elif sub == '3':
        while True:
            new_bobot = input('New Bobot [1-100]: ').strip()
            if new_bobot.isdecimal() and 1 <= int(new_bobot) <= 100:
                tasks[index]['bobot'] = int(new_bobot)
                break
            print('Bobot invalid')
        while True:
            new_diff = input('New Difficulty [1-5]: ').strip()
            if new_diff.isdecimal() and int(new_diff) in DIFFICULTY_LIST:
                tasks[index]['difficulty'] = int(new_diff)
                break
            print('Difficulty invalid')
    else:
        print('Invalid option')
        return

    # hitung ulang skor, auto sort, dan save
    t = tasks[index]
    t['score'] = calculate_score(t['bobot'], t['difficulty'], t['jenis'], t['deadline'], t['status'])
    tasks = merge_sort(tasks)
    save_file()
    print('Task updated & re-sorted!')


# ==========================================
# 9. REMINDER DEADLINE
# ==========================================
def check_reminder():
    print('\n--- REMINDER DEADLINE ---')
    ada = False
    for task in tasks:
        if task['status'] == 'Belum':
            days = get_days_left(task['deadline'])
            if days < 0:
                print(f"[TELAT {abs(days)} HARI] {task['code']} - {task['name']} ({task['matkul']})")
                ada = True
            elif days == 0:
                print(f"[HARI INI] {task['code']} - {task['name']} ({task['matkul']})")
                ada = True
            elif days <= 3:
                print(f"[H-{days}] {task['code']} - {task['name']} ({task['matkul']})")
                ada = True

    if not ada:
        print('Aman, belum ada deadline mepet.')
    print('-------------------------')


# ==========================================
# EKSEKUSI PROGRAM (PALING BAWAH)
# ==========================================
if __name__ == '__main__':
    main()
