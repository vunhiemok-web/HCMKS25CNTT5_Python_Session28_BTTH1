def record_performance(employee):
    if not employee:
        print("Chưa có nhân sự nào được chọn!")
        return

    print("\n--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
    print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
    print("2. Cập nhật tiến độ KPI / Doanh số")

    task = input("Chọn tác vụ (1-2): ").strip()

    try:
        if task == "1":
            if hasattr(employee, 'conduct_class'):
                slots = employee.conduct_class()
                print(f"Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
                print(f"Số ca dạy hiện tại: {slots} ca.")
                print(f"Số giờ làm việc tích lũy: +2 giờ.")
            else:
                print("Chức năng này chỉ áp dụng cho Giảng viên và Hybrid Manager.")
        elif task == "2":
            amount = int(input("Nhập giá trị doanh số / tiến độ mới: "))
            result = employee.update_kpi(amount)
            print("Cập nhật KPI thành công!")
            if isinstance(result, dict):
                print(f"Doanh số tích lũy mới: {result['revenue']:,} VND.")
            elif hasattr(employee, 'revenue_generated'):
                print(f"Doanh số tích lũy mới: {employee.revenue_generated:,} VND.")
            else:
                print(f"Tiến độ cập nhật: {result}")
        else:
            print("Lựa chọn không hợp lệ!")
    except ValueError as e:
        print(e)