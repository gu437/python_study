"""
练习1：定义函数,根据年月日,计算星期。

输入：2020 9 15

输出：星期二

"""
import time


def get_weer_name(year, month, day):
    tuple_time = time.strptime(f"{year}年,{month}月,{day}日", "%Y年,%m月,%d日")
    judge(tuple_time[-3])


def judge(a):

    # if a == 0:
    #     print("星期一")
    # elif a == 1:
    #     print("星期二")
    # elif a == 2:
    #     print("星期三")
    # elif a == 3:
    #     print("星期四")
    # elif a == 4:
    #     print("星期五")
    # elif a == 5:
    #     print("星期六")
    # elif a == 6:
    #     print("星期日")

    dict_week={
        0:"星期一",
        1:"星期二",
        2:"星期三",
        3:"星期四",
        4:"星期五",
        5:"星期六",
        6:"星期日"
    }

    tuple_week=("星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日")
    print(tuple_week[a])
get_weer_name(2020, 9, 15)









