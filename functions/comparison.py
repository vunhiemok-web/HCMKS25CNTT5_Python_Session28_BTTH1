def compare_employees(current_employee, employees):
    if not current_employee or len(employees) < 2:
        print("Cần ít nhất 2 nhân sự để so sánh!")
        return

    print("\n--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
    print(f"Nhân sự hiện tại (A): {current_employee.name_employ} (Giờ công: {current_employee.working_hours} giờ)")

    print("\nDanh sách nhân sự khác:")
    for i, emp in enumerate(employees):
        if emp.id_employ != current_employee.id_employ:
            print(f"{i}. {emp.id_employ} - {emp.name_employ} ({emp.working_hours} giờ)")

    try:
        idx = int(input("Chọn nhân sự đối ứng (B): "))
        other = employees[idx]
        if other.id_employ == current_employee.id_employ:
            print("Không thể so sánh với chính mình!")
            return

        print(f"\n[Kết quả So sánh (__lt__)]: ", end="")
        if current_employee < other:
            print(f"Giờ công cống hiến của nhân sự A ÍT HƠN nhân sự B.")
        else:
            print(f"Giờ công cống hiến của nhân sự A NHIỀU HƠN hoặc BẰNG nhân sự B.")

        total_hours = current_employee + other
        print(f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm việc của cả 2 nhân sự là: {total_hours} giờ.")

    except (ValueError, IndexError, TypeError):
        print("Lựa chọn không hợp lệ!")