from __future__ import annotations
from abc import ABC, abstractmethod

class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000
    
    def __init__(self, employee_id, employee_name, **kwargs):
        self.employee_id = self.validate_employee_code(employee_id)
        self.employee_name = employee_name
        
        super().__init__(**kwargs)
        
        self.__working_hours = 0
    
    @property
    def working_hours(self):
        return self.__working_hours
    
    @abstractmethod
    def calculate_salary(self):
        return self.working_hours * self.base_salary_rate
    
    @abstractmethod
    def update_kpi(self, progress):
        pass
    
    @classmethod
    def update_base_salary_rate(cls, new_rate):
        cls.base_salary_rate = new_rate
    
    @staticmethod
    def validate_employee_code(emp_code: str):
        if not emp_code.startswith("RKE"):
            raise ValueError("Mã nhân viên phải bắt đầu bằng 'RKE'")
        
        if len(emp_code) != 10:
            raise ValueError("Mã nhân viên phải đủ 10 ký tự")
        
        return emp_code
                
    def _update_working_hours(self):
        self.__working_hours += 2
    
    def __add__(self, other: BaseEmployee):
        if not isinstance(other, type(self)):
            raise TypeError(f"Nhân viên không thuộc {self.company_name}")
        
        return self.working_hours + other.working_hours
    
    def __lt__(self, other: BaseEmployee):
        if not isinstance(other, type(self)):
            raise TypeError(f"Nhân viên không thuộc {self.company_name}")
        
        return self.working_hours < other.working_hours


class Lecturer(BaseEmployee):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        self.teaching_slots = 0
        
    def calculate_salary(self):
        return super().calculate_salary() + (self.teaching_slots * 500000)
    
    def update_kpi(self, progress):
        return super().update_kpi(progress)
    
    def conduct_class(self):
        self.teaching_slots += 1
        self._update_working_hours()
        

class AdmissionStaff(BaseEmployee):
    def __init__(self, kpi_target, **kwargs):
        self.kpi_target = kpi_target
        
        super().__init__(**kwargs)
        
        self.revenue_generated = 0
        
    def calculate_salary(self):
        return super().calculate_salary() + (self.revenue_generated * 0.05)

    def update_kpi(self, progress):
        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, **kwagrs):
        super().__init__(**kwagrs)

    def calculate_salary(self):
        return super().calculate_salary()
    
    def update_kpi(self, progress):
        return super().update_kpi(progress)


def display_employee(employees: list):
    for employee in employees:
        print(f"ID: {employee.employee_id} - Name: {employee.employee_name}")

employees = []

def check_duplicate_id(employees, employee_id):
    for employee in employees:
        if employee.employee_id == employee_id:
            return True
        
    return False

def init_contract(employees, class_name, has_kpi_target = False):
    while True:
        employee_id = input("Nhập vào id nhân viên: ")
        if check_duplicate_id(employees, employee_id):
            print("Đã tồn tại id. Vui lòng nhập lại")
            continue
        
        employee_name = input("Nhập vào tên nhân viên: ")
        
        try:
            if has_kpi_target:
                kpi_target = input("Nhập KPI target: ")
                return class_name(
                                employee_id = employee_id,
                                employee_name = employee_name,
                                kpi_target = float(kpi_target)
                            )

            return class_name(
                employee_id = employee_id,
                employee_name = employee_name
            )
            
        except ValueError as e:
            print(f"{e}. Vui lòng nhập lại")

while True:
    print("Chọn loại hợp đồng nhân sự:")
    print("1. Giảng viên")
    print("2. Tuyển sinh")
    print("3. Quản lý")
    print("4. Thoát")
    print("------------------------------------------------------")
    contract_choice = input("Nhập vào lựa chọn của bạn (1 - 4): ")
    
    match contract_choice:
        case "1":
            new_employee = init_contract(employees, Lecturer)
        
        case "2":
            new_employee = init_contract(employees, AdmissionStaff, True)
        
        case "3":
            new_employee = init_contract(employees, HybridManager, True)
        
        case "4":
            break
        
        case _:
            print("Lựa chọn không hợp lệ.")
            continue
        
    employees.append(new_employee)
    print("-"*50)
    display_employee(employees)
    print("-"*50)
