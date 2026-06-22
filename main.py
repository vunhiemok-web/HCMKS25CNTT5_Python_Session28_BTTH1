from functions.recruitment import recruit_employee
from functions.info_mro import show_employee_info
from functions.performance import record_performance
from functions.salary import calculate_and_display_salary
from functions.comparison import compare_employees
from functions.payroll import process_payroll

employees = []
current_employee = None

while True:
    print("""
===== RIKKEI EDUCATION HR SIMULATOR PRO =====
1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)
2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)
3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)
4. Tổng hợp quỹ lương và ngân sách chi trả
5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)
6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)
7. Thoát chương trình
============================================== 
    """)

    choice_hr = input("Chọn chức năng (1-7): ").strip()

    match choice_hr:
        case "1":
            new_emp = recruit_employee()
            if new_emp:
                employees.append(new_emp)
                current_employee = new_emp  # Tự động chọn nhân sự vừa tuyển
        case "2":
            show_employee_info(current_employee)
        case "3":
            record_performance(current_employee)
        case "4":
            calculate_and_display_salary(current_employee)
        case "5":
            compare_employees(current_employee, employees)
        case "6":
            process_payroll(current_employee)
        case "7":
            print("Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
            break
        case _:
            print("Vui lòng chỉ nhập lựa chọn từ 1 - 7")
            continue