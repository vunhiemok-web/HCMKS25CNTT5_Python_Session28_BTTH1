class VietcombankCorporateService:
    def transfer_salary(self, employee, amount: int):
        print(f"[Hệ thống VCB Corporate] Đang kết nối tới cổng chi trả Rikkei...")
        print(f"Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,} VND tới nhân sự {employee.id_employ}.")


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount: int):
        print(f"[Hệ thống TCB Corporate] Đang kết nối tới cổng chi trả Rikkei...")
        print(f"Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,} VND tới nhân sự {employee.id_employ}.")