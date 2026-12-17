"""
    升序排列;从小到大
    list01 = [5, 65, 76, 87, 89, 9]
    一步步推导
"""

#第一个元素是最小值
# list01 = [5, 65, 76, 87, 89, 9]
# for i in range(1,len(list01)):
#     if list01[0]>list01[i]:
#         list01[0],list01[i]=list01[i],list01[0]
# print(list01)
#
#第二个元素是最小值
# for i in range(2,len(list01)):
#     if list01[1]>list01[i]:
#         list01[1],list01[i]=list01[i],list01[1]
# print(list01)

#最终
list01 = [5, 65, 76, 87, 89, 9]
for a in range(len(list01)-1):
    for i in range(a+1,len(list01)):
        if list01[a]>list01[i]:
            list01[a],list01[i]=list01[i],list01[a]
print(list01)
#外层循环确定"第几个位置"，内层循环把它后面的元素逐一和它比
#外层定位置，内层找最小，交换到位 → 每轮排好一个元素
#外层循环逐一进内层循环被操作





































