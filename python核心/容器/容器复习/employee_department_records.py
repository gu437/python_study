# 员工字典(员工编号 部门编号 姓名 工资)
dict_employees = {
    1001: {"did": 9002, "name": "师父", "money": 60000},
    1002: {"did": 9001, "name": "孙悟空", "money": 50000},
    1003: {"did": 9002, "name": "猪八戒", "money": 20000},
    1004: {"did": 9001, "name": "沙僧", "money": 30000},
    1005: {"did": 9001, "name": "小白龙", "money": 15000}
}
# 部门列表
list_departments = [
    {"did": 9002, "title": "销售部"},
    {"did": 9001, "title": "教学部"},
    {"did": 9003, "title": "品保部"}
]
"""
-- 1. 打印所有员工信息
格式：xx的员工编号是xx,部门编号是xx,月薪xx
"""
for key,value in dict_employees.items():
    print(f"{value['name']}的员工编号是{key},部门编号是{value['did']},月薪{value['money']}")
print("====================================================")
"""
-- 2. 打印所有月薪大于2w的员工信息
格式：xx的员工编号是xx,部门编号是xx,月薪xx
"""
for key,value in dict_employees.items():
    if value["money"]>20000:
        print(f"{value['name']}的员工编号是{key},部门编号是{value['did']},月薪{value['money']}")
print("====================================================")

"""
-- 3. 在部门列表中查找编号最小的部门
"""
# 3. 在部门列表中查找编号最小的部门
min_did=list_departments[0]["did"]
for item in list_departments:
    if min_did>item["did"]:
        min_did=item["did"]
print(f"部门列表中编号最小的部门为{item['did']}")
print("====================================================")
"""
-- 4. 根据部门编号对部门列表升序排列
"""
for i in range(len(list_departments)-1):
    for j in range(i+1,len(list_departments)):
        if list_departments[i]["did"]>list_departments[j]["did"]:
            list_departments[i],list_departments[j]=list_departments[j],list_departments[i]
print(list_departments)


# 需求：根据条件删除多个元素
list01 = [10, 20, 33, 40, 51, 60, 70, 80]

# 漏删：索引向后,元素向前
# 越界：删除前确定最大索引,但随着删除过程会减少
# for i in range(len(list01)):# 0 1 2 3.. 7
#     if list01[i] % 2 ==0:
#         del list01[i]

for i in range(len(list01) - 1, -1, -1):
    if list01[i] % 2 == 0:
        del list01[i]
print(list01)

#必须进行倒序删除，如果是正向删除，比如你删除了索引0那么本来索引1的数就变成了
# 索引0的数(前面少一个他得补)


