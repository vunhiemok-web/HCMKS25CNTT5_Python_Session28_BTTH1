from utils.employee import Lecturer, AdmissionStaff, HybridManager


def recruit_employee():
    print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
    print("1. Lecturer (Giảng viên chuyên trách)")
    print("2. Admission Staff (Nhân viên Tuyển sinh)")
    print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")

    choice = input("Chọn loại nhân sự (1-3): ").strip()

    emp_code = input("Nhập mã nhân sự 10 ký tự: ").strip().upper()
    name = input("Nhập họ và tên: ").strip()

    try:
        if choice == "1":
            emp = Lecturer(id_employ=emp_code, name_employ=name)
            print(f"Tuyển dụng Giảng viên thành công!")
        elif choice == "2":
            emp = AdmissionStaff(id_employ=emp_code, name_employ=name)
            print(f"Tuyển dụng Nhân viên Tuyển sinh thành công!")
        elif choice == "3":
            emp = HybridManager(id_employ=emp_code, name_employ=name)
            print(f"Tuyển dụng Hybrid Manager thành công!")
        else:
            print("Loại nhân sự không hợp lệ!")
            return None

        print(f"Tên nhân sự: {emp.name_employ}")
        return emp
    except ValueError as e:
        print(e)
        return None