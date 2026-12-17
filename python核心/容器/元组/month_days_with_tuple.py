"""
    用容器的思想改造下列代码
"""


month=int(input('请输入月份:'))
if 1<=month<=12:
    if month==2:
        print('29天')
    elif month==4 or month==6 or month==9 or month==11:
        print('30天')
    else:
        print('31')
else:
    print('请输入正确的月份')

month=int(input("请输入月份:"))
tuple_days = (31,29,31,30,31,30,31,31,30,31,30,31)
print(tuple_days[0]) #一月天数
print(tuple_days[4]) #五月天数
print(tuple_days[month-1]) # month月天数