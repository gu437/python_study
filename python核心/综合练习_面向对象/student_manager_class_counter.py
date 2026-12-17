"""
学生信息管理系统
    练习：将Controller中start_id,
        由实例变量改为类变量
        由类方法操作类变量

        多个对象互相影响 --> 大家数据 --> 类变量
        多个对象互不影响 --> 自己数据 --> 实例变量

"""

class StudentModel:
    def __init__(self, name="", age=0, score=0, sid=0):
        self.name = name
        self.age = age
        self.score = score
        # 全球唯一标识符
        self.sid = sid


class StudentView:
    def __init__(self):
        self.controller = StudentController()

    def display_menu(self):
        print("1键录入学生信息")
        print("2键显示学生信息")
        print("3键删除学生信息")
        print("4键修改学生信息")

    def select_menu(self):
        item = input("请您输入选项:")
        if item == "1":
            self.input_student_info()
        elif item == "2":
            self.dislay_students()
        elif item == "3":
            self.delete_student()
        elif item == "4":
            self.modity_student()

    def input_student_info(self):
        stu = StudentModel()
        # 用一个Model包装多个数据
        stu.name = input("请输入学生姓名:")
        stu.age = int(input("请输入学生年龄:"))
        stu.score = int(input("请输入学生成绩:"))
        # stu.sid 由controller负责赋值
        # 将stu传递给controller...
        self.controller.add_student(stu)

    def dislay_students(self):
        for item in self.controller.__list_student:
            print(f"{item.name}的编号是{item.sid}，年龄是{item.age}，成绩是{item.score}")

    def delete_student(self):
        sid = int(input("请输入学生编号:"))
        if self.controller.remove_student(sid):
            print("删除成功")
        else:
            print("删除失败")

    def modity_student(self):
        stu = StudentModel()
        stu.sid = int(input("请输入学生编号:"))
        stu.name = input("请输入学生姓名:")
        stu.age = int(input("请输入学生年龄:"))
        stu.score = int(input("请输入学生成绩:"))
        if self.controller.update_student(stu):
            print("修改成功")
        else:
            print("修改失败")

"""
将CommodityController中的列表作为私有变量
    并添加只读属性
"""

class StudentController:
    """
    学生控制器：负责管理所有学生，提供核心功能。
    """
    start_id = 1001

    @classmethod
    def logo(cls,new_stu):
        new_stu.sid = cls.start_id
        cls.start_id += 1


    def __init__(self):
        self.__list_student = []
        
    @property #对于本类，操作私有变量时，属性不执行。
    def list_student(self):
        return self.__list_student


    def add_student(self, new_stu):
        # 自增长
        self.logo(new_stu)
        self.__list_student.append(new_stu)

    def remove_student(self, sid):
        for i in range(len(self.__list_student)):  # 比如存了3个学生，列表长度就是3。
            if self.__list_student[i].sid == sid:
                del self.__list_student[i]
                return True
        return False

    def update_student(self, stu):
        for item in self.__list_student:
            if item.sid == stu.sid:
                # item.name = stu.name
                # item.age = stu.age
                # item.score = stu.score
                item.__dict__ = stu.__dict__
                return True
            return False


# -------------入口-------------
view = StudentView()
while True:
    view.display_menu()
    view.select_menu()