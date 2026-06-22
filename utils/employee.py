from abc import ABC, abstractmethod


class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, id_employ: str, name_employ: str, **kwargs):
        self.id_employ = self.validate_employee_code(id_employ)
        self.name_employ = self._normalize_name(name_employ)
        self.__working_hours = 0
        super().__init__(**kwargs)

    @staticmethod
    def validate_employee_code(emp_code: str) -> str:
        """Kiểm tra mã nhân sự phải bắt đầu bằng RKE và đúng 10 ký tự"""
        if not emp_code.startswith("RKE") or len(emp_code) != 10:
            raise ValueError("Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")
        return emp_code

    def _normalize_name(self, name: str) -> str:
        """Chuẩn hóa họ tên: in hoa, xóa khoảng trắng thừa"""
        return " ".join(name.strip().upper().split())

    @classmethod
    def update_base_salary_rate(cls, new_rate: int):
        cls.base_salary_rate = new_rate

    @property
    def working_hours(self):
        return self.__working_hours

    def _add_working_hours(self, hours: int):
        """Phương thức nội bộ để tăng giờ làm việc (dùng trong conduct_class)"""
        if hours > 0:
            self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other):
        """Nạp chồng toán tử + : cộng giờ làm việc"""
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        """Nạp chồng toán tử < : so sánh giờ làm việc"""
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

    def __str__(self):
        return f"{self.name_employ} ({self.id_employ})"


class Lecturer(BaseEmployee):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.teaching_slots = 0

    def calculate_salary(self):
        base = self.working_hours * self.base_salary_rate
        teaching_bonus = self.teaching_slots * 500000
        return base + teaching_bonus

    def update_kpi(self, progress: int):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        # Lecturer cập nhật theo ca dạy
        self.teaching_slots += progress
        self._add_working_hours(2 * progress)
        return self.teaching_slots

    def conduct_class(self):
        """Ghi nhận đứng lớp (tăng 1 ca và 2 giờ)"""
        self.teaching_slots += 1
        self._add_working_hours(2)
        return self.teaching_slots


class AdmissionStaff(BaseEmployee):
    def __init__(self, kpi_target: int = 100000000, **kwargs):
        super().__init__(**kwargs)
        self.revenue_generated = 0
        self.kpi_target = kpi_target

    def calculate_salary(self):
        base = self.working_hours * self.base_salary_rate
        commission = self.revenue_generated * 0.05
        return base + commission

    def update_kpi(self, progress: int):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.revenue_generated += progress
        return self.revenue_generated


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, **kwargs):
        # MRO sẽ tự động xử lý: Lecturer -> AdmissionStaff -> BaseEmployee
        super().__init__(**kwargs)
        # Khởi tạo thêm revenue_generated từ AdmissionStaff
        self.revenue_generated = 0

    def calculate_salary(self):
        # Kết hợp cả 2 cơ chế lương
        lecturer_part = Lecturer.calculate_salary(self)
        # Thêm hoa hồng (vì AdmissionStaff.calculate_salary không được gọi trực tiếp do MRO)
        commission = self.revenue_generated * 0.05
        return lecturer_part + commission

    def update_kpi(self, progress: int):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        # Cập nhật cả ca dạy và doanh số
        self.teaching_slots += 1
        self._add_working_hours(2)
        self.revenue_generated += progress
        return {"teaching_slots": self.teaching_slots, "revenue": self.revenue_generated}