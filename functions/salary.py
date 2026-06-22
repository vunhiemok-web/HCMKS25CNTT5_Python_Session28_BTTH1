def calculate_and_display_salary(employee):
    if not employee:
        print("Chưa có nhân sự nào được chọn!")
        return

    salary = employee.calculate_salary()
    print("\n--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
    print(f"Nhân sự: {employee.name_employ} (Loại: {type(employee).__name__})")
    print(f"Mức lương cơ sở hệ thống: {employee.base_salary_rate:,} VND")
    print(f"Số giờ làm việc tích lũy: {employee.working_hours} giờ")
    print(f"Lương cứng tính theo giờ: {employee.working_hours * employee.base_salary_rate:,} VND")

    if hasattr(employee, 'teaching_slots'):
        print(f"Phụ cấp ca dạy: {employee.teaching_slots * 500000:,} VND")
    if hasattr(employee, 'revenue_generated'):
        print(f"Hoa hồng tuyển sinh: {int(employee.revenue_generated * 0.05):,} VND")

    print(f"Tổng lương thực nhận tháng này: {salary:,} VND")