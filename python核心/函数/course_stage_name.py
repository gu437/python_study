"""
创建函数，根据课程阶段计算课程名称，
number = input("请输入课程阶段数:")
if number == "1":
    print("Python语言核心编程")
elif number == "2":
    print("Python高级软件技术")
elif number == "3":
    print("web全栈")
elif number == "4":
    print("项目实战")
elif number == "5":
    print("数据分析、人工智能")
"""
# number = input("请输入课程阶段数:")
# if number == "1":
#     print("Python语言核心编程")
# elif number == "2":
#     print("Python高级软件技术")
# elif number == "3":
#     print("web全栈")
# elif number == "4":
#     print("项目实战")
# elif number == "5":
#     print("数据分析、人工智能")

# course_name={1:"Python语言核心编程",
#              2:"Python高级软件技术",
#              3:"web全栈",
#              4:"项目实战",
#              5:"数据分析、人工智能"}
#
# def find_course_name(number):
#     """
#     根据课程阶段计算课程名称
#     :param number: int类型，课程阶段
#     :return: value类型，课程名称
#     """
#     for key,value in course_name.items():
#         if number==key:
#             return value
#
# name=find_course_name(88)
# print(name)



def find_course_name(number):
    """
    根据课程阶段计算课程名称
    :param number: int类型，课程阶段
    :return: str类型，课程名称
    """
    course_name = {1: "Python语言核心编程",
                   2: "Python高级软件技术",
                   3: "web全栈",
                   4: "项目实战",
                   5: "数据分析、人工智能"}
    if number in course_name:
        return course_name[number]

name=find_course_name(3)
print(name)




























