class EmployeeController:
    def __init__(self):
        self.__list_employee = []

    def add_employee(self,emp):
        if isinstance(emp,Employee):
            self.__list_employee.append(emp)

    def get_total_salary(self):
        total_salary = 0
        for item in self.__list_employee:
            total_salary += item.calculate_salary()
        return total_salary


class Employee:
    def calculate_salary(self):
        pass

#----------------------------------------------------------


class Programmer(Employee):
    def __init__(self, base_salary, bonus):
        self.base_salary = base_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.bonus


class Tester(Employee):
    def __init__(self, base_salary, bug_count):
        self.base_salary = base_salary
        self.bug_count = bug_count

    def calculate_salary(self):
        return self.base_salary + self.bug_count * 5

#----------------------------------------------------------------

controller = EmployeeController()
controller.add_employee(Programmer(10000, 1000000))
controller.add_employee(Tester(5000, 2))
controller.add_employee("大爷")
print(controller.get_total_salary())