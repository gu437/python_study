"""
    输入y继续,不输入y退出程序
"""
# condition = 'y'
# while  condition == 'y':
#     sex = input('请输入您的性别：')
#     if sex == '男':
#         print('你好先生')
#     elif sex == '女':
#         print('你好女士')
#     else:
#         print('输入有误')
#     if input('输入y继续:') == 'y':
#         condition = 'y'
#     else:
#         break

#============================================

while  True:
    sex = input('请输入您的性别：')
    if sex == '男':
        print('你好先生')
    elif sex == '女':
        print('你好女士')
    else:
        print('输入有误')
    if input('输入y继续:') != 'y':
        break