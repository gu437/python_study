from bll import StudentController
from model import StudentModel


class StudentView:
    def __init__(self):
        self.__controller = StudentController()

    def main(self):
        while True:
            self.__display_menu()
            self.__select_menu()

    def get_score(self,information):
        while True:
            try:
                a = int(input(information))
                return a
            except:
                print("格式不正确，重新输入")

    def __display_menu(self):
        print("1键录入学生信息")
        print("2键显示学生信息")
        print("3键删除学生信息")
        print("4键修改学生信息")

    def __select_menu(self):
        item = input("请您输入选项:")
        if item == "1":
            self.__input_student_info()
        elif item == "2":
            self.__dislay_students()
        elif item == "3":
            self.__delete_student()
        elif item == "4":
            self.__modity_student()

    def __input_student_info(self):
        stu = StudentModel()
        # 用一个Model包装多个数据
        stu.name = input("请输入学生姓名:")
        stu.age = self.get_score("请输入学生年龄:")
        stu.score = self.get_score("请输入学生成绩:")
        # stu.sid 由controller负责赋值
        # 将stu传递给controller...
        self.__controller.add_student(stu)

    def __dislay_students(self):
        for item in self.__controller.list_student:
            print(f"{item.name}的编号是{item.sid}，年龄是{item.age}，成绩是{item.score}")

    def __delete_student(self):
        sid = int(input("请输入学生编号:"))
        if self.__controller.remove_student(sid):
            print("删除成功")
        else:
            print("删除失败")

    def __modity_student(self):
        stw = StudentModel()
        stw.sid = int(input("请输入学生编号:"))
        stw.name = input("请输入学生姓名:")
        stw.age = int(input("请输入学生年龄:"))
        stw.score = int(input("请输入学生成绩:"))
        if self.__controller.update_student(stw):
            print("修改成功")
        else:
            print("修改失败")
