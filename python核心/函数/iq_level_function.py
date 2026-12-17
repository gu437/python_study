"""
创建函数,计算IQ等级
ma = int(input("请输入你的心理年龄："))
ca = int(input("请输入你的实际年龄："))
iq = ma / ca * 100
if iq>= 140:
	print("天才")
elif iq >= 120:#140>iq>=120
    print("超常")
elif iq >= 110:#120>iq>=110
    print("聪慧")
elif iq >= 90:#110>iq>=90
    print("正常")
elif iq >= 80:#90>iq>=80
    print("迟钝")
else:
    print("低能")#80>iq
"""
# def calculate_iq_name(ma, ca):
#     iq = ma / ca * 100
#     if iq>= 140:
#         return"天才"
#     elif iq >= 120:
#         return"超常"
#     elif iq >= 110:
#         return"聪慧"
#     elif iq >= 90:
#         return"正常"
#     elif iq >= 80:
#         return"迟钝"
#     return"低能"
# name = calculate_iq_name(25, 22)
# print(name)

#===========================================

def calculate_iq_name(ma, ca):
    """
    计算IQ等级
    :param ma:  int类型，心理年龄
    :param ca: int类型，实际年龄
    :return: str类型，IQ等级
    """
    iq = ma / ca * 100
    if 140 <= iq: return "天才"
    if 120 <= iq: return "超常"
    if 110 <= iq: return "聪慧"
    if 90 <= iq: return "正常"
    if 80 <= iq: return "迟钝"
    return "低能"

name = calculate_iq_name(25, 22)
print(name)

































