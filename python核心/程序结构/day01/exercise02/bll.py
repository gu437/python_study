"""
练习2：将信息管理系统拆分为4个模块
student_info_manager_system.py

    (1) 创建目录student_info_manager_system

    (2) 创建模块bll,存储XXController
        业务逻辑层 business logic layer

    (3) 创建模块usl,存储XXView
        用户显示层 user show layer

    (4) 创建模块model,存储XXModel

    (5) 创建模块main,存储调用XXView的代码
"""



class StudentController:
    """
    学生控制器：负责管理所有学生，提供核心功能。
    """

    def __init__(self):
        self.list_student = []
        self.start_id = 1001

    def add_student(self, new_stu):
        # 自增长
        new_stu.sid = self.start_id
        self.start_id += 1
        self.list_student.append(new_stu)

    def remove_student(self, sid):
        for i in range(len(self.list_student)):  # 比如存了3个学生，列表长度就是3。
            if self.list_student[i].sid == sid:
                del self.list_student[i]
                return True
        return False

    def update_student(self, stw):
        for item in self.list_student:
            if item.sid == stw.sid:
                # item.name = stu.name
                # item.age = stu.age
                # item.score = stu.score
                item.__dict__ = stw.__dict__
                return True
            return False


