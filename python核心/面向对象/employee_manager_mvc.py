"""
1.修改员工信息管理系统
-- 将controller中start_id由实例变量改类变量
-- 封装MVC,对外提供必要的功能,隐藏实现细节
"""
class StaffModel:
    def __init__(self, name="", salary=0, employee_id=0, department_code=0):
        self.name = name
        self.salary = salary
        self.employee_id = employee_id
        self.department_code = department_code


class StaffView:
    def __init__(self):
        self.__scr = StaffController()

    def mian(self):
        self.__options()
        self.__menu()


    def __options(self):
        print("(1)录入员工信息")
        print("(2)删除员工信息")
        print("(3)查看员工信息")
        print("(4)修改员工信息")



    def __menu(self):
        no = input("请输入操作序号：")
        if no == "1":
            self.__configuration_information()
        elif no == "2":
            self.__proof()
        elif no == "3":
            self.__check()
        elif no == "4":
            self.__revise()

    def __configuration_information(self):
        sml = StaffModel()
        sml.name = input("请输入姓名：")
        sml.salary = int(input("请输入工资："))
        sml.department_code = int(input("请输入部门编号："))
        self.__scr.enter_information(sml)

    def __proof(self):
        self.__evidence_a = int(input("请输入员工编号："))
        if self.__scr.delete_message(self.__evidence_a):
            print("删除成功")
        else:
            print("删除失败")

    def __check(self):
        for item in self.__scr.staff_list:
            print(
                f"员工姓名：{item.name}，工资：{item.salary}，员工编号：{item.employee_id}，部门编号：{item.department_code}")

    def __revise(self):
        sml_m = StaffModel()
        sml_m.employee_id = int(input("请输入员工编号："))
        sml_m.name = input("请输入员工姓名：")
        sml_m.salary = int(input("请输入员工工资："))
        sml_m.department_code = int(input("请输入员工部门编号："))
        if self.__scr.modify(sml_m):
            print("修改成功")
        else:
            print("修改失败")


class StaffController:

    employee_id = 1001

    def __init__(self):
        self.staff_list = []


    def enter_information(self, smls):
        smls.employee_id = self.employee_id
        self.employee_id += 1
        self.staff_list.append(smls)

    def delete_message(self, evidence_a):
        for i in range(len(self.staff_list)):
            if self.staff_list[i].employee_id == evidence_a:
                del self.staff_list[i]
                return True
        return False

    def modify(self, sml_m):
        for i in range(len(self.staff_list)):
            if self.staff_list[i].employee_id == sml_m.employee_id:
                self.staff_list[i].name = sml_m.name
                self.staff_list[i].salary = sml_m.salary
                self.staff_list[i].department_code = sml_m.department_code
                return True
        return False


boss = StaffView()
while True:
    boss.mian()



