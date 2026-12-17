# 2. 员工列表(员工编号 部门编号 姓名 工资)
list_employees = [
    {"eid": 1001, "did": 9002, "name": "师父", "money": 60000},
    {"eid": 1002, "did": 9001, "name": "孙悟空", "money": 50000},
    {"eid": 1003, "did": 9002, "name": "猪八戒", "money": 20000},
    {"eid": 1004, "did": 9001, "name": "沙僧", "money": 30000},
    {"eid": 1005, "did": 9001, "name": "小白龙", "money": 15000},
]

"""
(1). 定义函数,打印所有员工信息,
    格式：xx的员工编号是xx,部门编号是xx
"""
def print_employee_information():
    for item in list_employees:
        print(f"{item["name"]}的员工编号是{item["eid"]}，部门编号是{item["did"]}")
print_employee_information()
print("==========================================================================")
"""
(2). 定义函数,打印所有月薪大于2w的员工信息,
    格式：xx的员工编号是xx,部门编号是xx
"""
def printing_monthly_salary_greater_than_20000():
    for item in list_employees:
        if item["money"]>20000:
            print(f"{item["name"]}的员工编号是{item["eid"]}，部门编号是{item["did"]}")
printing_monthly_salary_greater_than_20000()

print("================================================================")

#(3). 定义函数,获取薪资最低的员工

def get_the_lowest_salary():
    minimum=list_employees[0]
    for item in list_employees:
        if item["money"]<minimum["money"]:
            minimum=item
    return minimum

print(get_the_lowest_salary())

print("===========================================")

#(4). 定义函数,根据薪资对员工列表升序排列

def sort_the_employee_list_in_ascending_order():
    for i in range(len(list_employees)-1):
        for j in range(i+1,len(list_employees)):
            if list_employees[i]["money"]>list_employees[j]["money"]:
                list_employees[i],list_employees[j]=list_employees[j],list_employees[i]

sort_the_employee_list_in_ascending_order()
print(list_employees)


shang_pin_info = {
    101: {"name": "屠龙刀", "price": 10000},
    102: {"name": "倚天剑", "price": 10000},
    103: {"name": "九阴白骨爪", "price": 8000},
    104: {"name": "九阳神功", "price": 9000},
    105: {"name": "降龙十八掌", "price": 8000},
    106: {"name": "乾坤大挪移", "price": 10000}
}
#基于该商品清单，编写购买程序



