"""
练习：
定义函数,根据小时、分钟、秒,计算总秒数
调用：提供小时、分钟、秒
调用：提供分钟、秒
调用：提供小时、秒
调用：提供分钟
"""

def calculate_the_total_number_of_seconds(hour=1,minute=1,second=1):
    a=hour*60**2
    b=minute*60
    return a+b+second


print(calculate_the_total_number_of_seconds(1,32,8))
print(calculate_the_total_number_of_seconds(minute=23,second=21))
print(calculate_the_total_number_of_seconds(hour=1,minute=11))
print(calculate_the_total_number_of_seconds(minute=21))







































