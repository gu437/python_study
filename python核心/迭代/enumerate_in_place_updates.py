"""
练习1：将列表中所有奇数设置为None

练习2：将列表中所有偶数自增1
"""
list01 = [54, 0, 65, 65, 7, 0]
for i, item in enumerate(list01):
    if item%2!=0:
        list01[i]=None
print(list01)


list02 = [54, 0, 65, 65, 7, 0]
for i, item in enumerate(list02):
    if item%2==0:
        list02[i]+=1
print(list02)
