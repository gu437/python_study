# quantity=int(input('人数:'))
# weight=int(input('重量:'))
# if weight<=1000 and quantity<=10:
#     print('电梯正常运行')
# else:
#     print('电梯超载')
#======================================
# while True:
#     age=int(input('请输入年龄:'))
#     if 0<=age<=6:
#         print('童年')
#     if 7<=age<=17:
#         print('少年')
#     if 18<=age<=40:
#         print('青年')
#     if 41<=age<=65:
#         print('中年')
#     if 65<age:
#         print('老年')
#==================================
initial=3
while initial>0:
    account=input('请输入账号:')
    password=input('请输入密码:')
    if account=='qtx' and password=='123456':
        print('登录成功')
        break
    elif initial>1:
        initial -= 1
        print('登录失败\n你还剩' + str(initial) + '次机会')
    elif initial==1:
        print('登录失败')
        break







































