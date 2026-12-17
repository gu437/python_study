"""
练习：使用学生列表封装以下三个列表中数据

list_student_name = ["悟空", "八戒", "白骨精"]

list_student_age = [28, 25, 36]

list_student_sex = ["男", "男", "女"]
"""

list_student_name = ["悟空", "八戒", "白骨精"]

list_student_age = [28, 25, 36]

list_student_sex = ["男", "男", "女"]

map=[]

def add_all(a):
    map.append(a)

add_all(list_student_name)
add_all(list_student_age)
add_all(list_student_sex)

new_map = []
for item in zip(*map):
    new_map.append(list(item))
print(new_map)

#========================================

class Student:
    def __init__(self, name="", age=0, sex="")
        self.name = name
        self.age = age
        self.sex = sex

list_student_name = ["悟空", "八戒", "白骨精"]
list_student_age = [28, 25, 36]
list_student_sex = ["男", "男", "女"]