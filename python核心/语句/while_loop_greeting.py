"""
    while --- 延长程序的生命
        while True:     #让程序一直循环
            循环体
            if 条件:
                break    #结束程序循环
"""
#from pprint import pprint

while True:
    sex = input('请输入您的性别：')
    if sex == '男':
        print('你好先生')
    elif sex == '女':
        print('你好女士')
    else:
        print('输入有误')
    if input('输入q退出程序:') == 'q':
        break




























