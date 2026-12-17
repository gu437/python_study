"""
在终端中获取颜色（RGBA），打印描述信息，否则提示颜色不对
    "R"->"红色"
    "G"->"绿色"
    "B"->"蓝色"
    "A"->"透明度"
"""

# color=input("请输入颜色代号：")
# demo1={"R":"红色","G":"绿色","B":"蓝色","A":"透明度"}
# if color in ("R","G","B","A"):
#     print(demo1[color])
# else:
#     print("颜色不存在！")

# ============================================================

"""
将列表中的数字累减
    list02=[5,1,4,6,7,4,6,8,5]
    
"""
list02 = [5, 1, 4, 6, 7, 4, 6, 8, 5]
result = list02[0]
for i in range(1, len(list02)):
    result -= list02[i]
print(result)

# ===========================================================
"""
在数字列表中查找最大的数字(自定义算法)
算法：
[170 ， 160 ， 180 ， 165]
假设第一个就是最大值
使用假设的和第二个进行比较，发现更大的就替换假设的
使用假设的和第三个进行比较，发现更大的就替换假设的
使用假设的和第四个进行比较，发现更大的就替换假设的
最后，假设的就是最大的。
"""
list01 = [170, 160, 180, 165]

# if max_value < list01[1]:
#     max_value = list01[1]
# if max_value < list01[2]:
#     max_value = list01[2]
# if max_value < list01[3]:
#     max_value = list01[3]

max_value = list01[0]
for i in range(1, len(list01)):
    if max_value < list01[i]:
        max_value = list01[i]
print(max_value)

"""
(选做)彩票：双色球
红色：6个  1--33之间的整数  不能重复
蓝色：1个  1--16之间的整数
1) 随机产生一注彩票(列表(前六个是红色，最后一个蓝色)
2) 在终端中录入一支彩票
要求：满足彩票的规则。
"""

red = set()
blue = []

for i in range(1, 34):
    red.add(i)
for i in range(1, 17):
    blue.append(i)
