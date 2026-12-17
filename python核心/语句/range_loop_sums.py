"""
    for循环计数
"""
# # 语法1:range(开始，结束，间隔)
# # 注意:不包含结束值
# for number in range(1, 6, 1):
#     print(number)
# #==================================
# # 语法2:range(开始,结束)
# # 注意:间隔默认为1
# for number in range(1, 6):
#     print(number)
# #====================================
# # 语法3:range(结束)
# # 注意:开始默认为0
# for number in range(6):
#     print(number)




number_new=0
for number in range(4):
    number_new+=number
print(number_new)
#========================
number_new=0
for number in range(2,7):
    number_new+=number
print(number_new)
#======================
number_new=0
for number in range(1,8):
    if number%2!=0:
        number_new+=number
print(number_new)
#=========================
number_new=0
for number in range(8,3,-1):
    number_new+=number
print(number_new)
#=========================
number_new=0
for number in range(-1,-6,-1):
    number_new+=number
print(number_new)
























