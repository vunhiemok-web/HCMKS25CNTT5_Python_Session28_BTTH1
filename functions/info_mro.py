def show_employee_info(employee):
    if not employee:
        print("Chưa có nhân sự nào được chọn!")
        return

    print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
    print(f"Loại nhân sự: {type(employee).__name__}")
    print(f"Tổ chức: {employee.company_name}")
    print(f"Mã nhân sự: {employee.id_employ}")
    print(f"Họ và tên: {employee.name_employ}")
    print(f"Số giờ làm việc: {employee.working_hours} giờ")

    if hasattr(employee, 'teaching_slots'):
        print(f"Số ca đã dạy: {employee.teaching_slots} ca")
    if hasattr(employee, 'revenue_generated'):
        print(f"Doanh số mang về: {employee.revenue_generated:,} VND")

    print(f"\nMRO (Method Resolution Order): {type(employee).__mro__}")