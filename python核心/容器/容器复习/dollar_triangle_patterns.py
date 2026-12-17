"""
在终端打印
$
$$
$$$
$$$$
"""

#两层循环嵌套

#以下两种均可

for i in range(0,5):
    for a in range(0,1):
        print("$"*i)

for r in range(4):  #
    for c in range(r + 1):
        print("$", end="")
    print()  # 换行