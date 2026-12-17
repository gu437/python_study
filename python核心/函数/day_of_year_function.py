"""
定义函数，根据年月日计算是这一年的第几天.
如果2月是闰年,则29天平年28
"""
def calculate_the_number_of_days(year,month,day):
    """
    根据年月日计算是这一年的第几天
    :param month: int类型，当前月份
    :param day: int类型，当前月份的第几天
    :param year: int类型，当前的年份 如2001
    :return: int类型，当前月份，当前月份第几天，这一年的第几天
    """
    days_of_month = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if month>2:
        tow_day=february(year)
        days_of_month[1]=tow_day
    total_days = sum(days_of_month[:month - 1])
    total_days += day
    return month,day,total_days


def february(tow_year):
    """
    根据年份计算本年2月份有多少天
    :param tow_year: int类型，当前年份
    :return: int类型，本年2月份的天数
    """
    if tow_year % 4 == 0 and tow_year % 100 != 0 or tow_year % 400 == 0:
        return 29
    else:
        return 28


number_of_days=calculate_the_number_of_days(2025,4,23)

print(f"{number_of_days[0]}月{number_of_days[1]}日是第{number_of_days[2]}天.")


#========================================================================================
def calculate_the_number_of_days(year,month,day):
    """
    根据年月日计算是这一年的第几天
    :param year: int类型，当前的年份 如2001
    :param month: int类型，当前月份
    :param day: int类型，当前月份的第几天
    :return: tuple类型，当前月份，当前月份第几天，这一年的第几天
    """
    days_of_month = (31, february(year), 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    total_days = sum(days_of_month[:month - 1])
    total_days += day
    return month,day,total_days


def february(tow_year):
    """
    根据年份计算本年2月份有多少天
    :param tow_year: int类型，当前年份
    :return: int类型，本年2月份的天数
    """
    if tow_year % 4 == 0 and tow_year % 100 != 0 or tow_year % 400 == 0:
        return 29
    return 28


number_of_days=calculate_the_number_of_days(2025,4,23)

print(f"{number_of_days[0]}月{number_of_days[1]}日是第{number_of_days[2]}天.")




















