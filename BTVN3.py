"""
1. validate_gender(gender_input)
Input: gender_input (str)
Output: bool
Nhiệm vụ: Kiểm tra giới tính hợp lệ.

2. find_patient_index(patient_list, patient_id)
Input: patient_list (list), patient_id (str)
Output: int
Nhiệm vụ: Tìm vị trí bệnh nhân theo mã.

3. display_patients(patient_list)
Input: patient_list (list)
Output: None
Nhiệm vụ: Hiển thị danh sách bệnh nhân.

4. add_patient(patient_list)
Input: patient_list (list)
Output: None
Nhiệm vụ: Tiếp nhận bệnh nhân mới.

5. update_diagnosis(patient_list)
Input: patient_list (list)
Output: None
Nhiệm vụ: Cập nhật chẩn đoán bệnh.

6. search_by_disease(patient_list)
Input: patient_list (list)
Output: None
Nhiệm vụ: Tìm kiếm bệnh nhân theo tên bệnh.
"""

patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def validate_gender(gender_input):
    """
    Kiểm tra giới tính có hợp lệ hay không.

    Args:
        gender_input (str): Giới tính người dùng nhập.

    Returns:
        bool: True nếu là Nam hoặc Nu, ngược lại False.
    """
    gender = gender_input.strip().lower()

    if gender in ("nam", "nu"):
        return True

    return False

def find_patient_index(patient_list, patient_id):
    """
    Tìm vị trí bệnh nhân theo mã.

    Args:
        patient_list (list): Danh sách bệnh nhân.
        patient_id (str): Mã bệnh nhân cần tìm.

    Returns:
        int: Vị trí bệnh nhân nếu tìm thấy, ngược lại trả về -1.
    """
    patient_id = patient_id.strip().upper()

    for index, patient in enumerate(patient_list):
        if patient[0] == patient_id:
            return index

    return -1

def display_patients(patient_list):
    """Hiển thị danh sách bệnh nhân."""
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    for index, patient in enumerate(patient_list, start=1):
        print(f"{index}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")

def add_patient(patient_list):
    """Tiếp nhận bệnh nhân mới."""
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if len(patient_id) == 0:
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip()

    if len(name) == 0:
        print("Tên bệnh nhân không được để trống!")
        return

    name = name.title()

    while True:
        gender = input("Nhập giới tính Nam/Nu: ").strip()

        if validate_gender(gender):
            gender = gender.title()
            break

        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    diagnosis = input("Nhập chẩn đoán bệnh: ").strip()

    if len(diagnosis) == 0:
        print("Chẩn đoán bệnh không được để trống!")
        return

    diagnosis = diagnosis.capitalize()

    patient = [patient_id, name, gender, diagnosis]

    patient_list.append(patient)

    print("Tiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    """Cập nhật chẩn đoán bệnh."""
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip()

    if len(patient_id) == 0:
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, patient_id)

    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id.upper()}!")
        return

    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")

    new_diagnosis = input("Nhập chẩn đoán mới: ").strip()

    if len(new_diagnosis) == 0:
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[index][3] = new_diagnosis.capitalize()

    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    """Tìm kiếm bệnh nhân theo tên bệnh."""
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    keyword = input("Nhập từ khóa tên bệnh: ").strip()

    if len(keyword) == 0:
        print("Từ khóa tìm kiếm không được để trống!")
        return

    count = 0

    print("\nKết quả tìm kiếm:")

    for patient in patient_list:
        if keyword.lower() in patient[3].lower():
            count += 1

            print(f"{count}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

def show_menu():
    print(
"""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
===========================================
"""
    )

def main():
    while True:
        show_menu()

        choice = input("Nhập lựa chọn của bạn: ").strip()

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
            continue

        choice = int(choice)

        if choice not in (1, 2, 3, 4, 5):
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
            continue

        match choice:
            case 1:
                display_patients(patients)

            case 2:
                add_patient(patients)

            case 3:
                update_diagnosis(patients)

            case 4:
                search_by_disease(patients)

            case 5:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break

main()