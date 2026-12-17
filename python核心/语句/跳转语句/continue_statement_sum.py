"""
    语句跳转语句
"""
# 需求:累加1--100之间所有整数
# 条件:数字能被3整除
# sum_value = 0
# for number in range(1, 101):
# # if number % 3 == 0:
#     if not number % 3:
#         sum_value += number
# print(sum_value)

# 练习:累加10--60之间，个位不是3/5/8的整数和。
# 思想：满足条件，干
initial = 0
for number in range(10, 61):
    if number % 10 != 3 and number % 10 != 5 and number % 10 != 8:
        initial += number
print(initial)

# 思想：不满足条件，跳
initial = 0
for number in range(10, 61):
    unit=number % 10
    if unit == 3 or unit == 5 or unit == 8:
        continue
    initial += number
print(initial)
