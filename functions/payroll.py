from utils.payment_services import VietcombankCorporateService, TechcombankCorporateService


def execute_payroll(payment_service, employee, amount: int):
    """Duck Typing: chỉ cần có phương thức transfer_salary"""
    try:
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        print("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật.")


def process_payroll(employee):
    if not employee:
        print("Chưa có nhân sự nào được chọn!")
        return

    print("\n--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
    print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
    print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")

    choice = input("Chọn cổng ngân hàng (1-2): ").strip()
    amount = int(input("Nhập số tiền giải ngân: ").strip())

    if choice == "1":
        service = VietcombankCorporateService()
    elif choice == "2":
        service = TechcombankCorporateService()
    else:
        print("Lựa chọn không hợp lệ!")
        return

    execute_payroll(service, employee, amount)