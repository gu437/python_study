"""
在终端录入4个同学的身高，打印最高值
"""
classmate_1=int(input('请输入第一位同学的身高:'))
classmate_2=int(input('请输入第二位同学的身高:'))
classmate_3=int(input('请输入第三位同学的身高:'))
classmate_4=int(input('请输入第四位同学的身高:'))
# if classmate_1>classmate_2:
#     if classmate_1>classmate_3:
#         if classmate_1>classmate_4:
#             print('同学一最高')
#         else:
#             print('同学四最高')
#     elif classmate_3>classmate_4:
#         print('同学三最高')
#     else:
#         print('同学四最高')
# elif classmate_2>classmate_3:
#     if classmate_2>classmate_4:
#         print('同学二最高')
#     else:
#         print('同学四最高')
# elif classmate_3>classmate_4:
#     print('同学三最高')
# else:
#     print('同学四最高')
max_value=classmate_1
if max_value<classmate_2:
    max_value=classmate_2
if max_value<classmate_3:
    max_value=classmate_3
if max_value<classmate_4:
    max_value=classmate_4
print('最高为:'+str(max_value))






















