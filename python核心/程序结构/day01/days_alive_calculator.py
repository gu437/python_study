"""
练习2：定义函数,根据生日(年月日),计算活了多天.

输入：2010 1 1

输出：从2010年1月1日到现在总共活了3910天
"""

import time

def live(year, month, day):
    # 将生日字符串解析为时间元组
    tuple_time = time.strptime(f"{year}年,{month}月,{day}日", "%Y年,%m月,%d日")
    # 生日的时间戳（秒）
    birth = time.mktime(tuple_time)
    # 当前时间戳（秒）
    now = time.time()
    # 相差秒数 -> 天数
    days = int((now - birth) // (24 * 60 * 60))
    print(f"从{year}年{month}月{day}日到现在总共活了{days}天")

live(2010, 1, 1)

"""
将员工管理系统分解为多模块usl,bll,model,main
"""