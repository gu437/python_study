"""
    自定义排序算法
    小结  -  算法


        1.  循环计数
            开始
            for/while...
                间隔
            结束


        2.  交换
            a, b  =  b, a


        3.  最值
            list01 = [5, 65, 76, 87, 89, 9]
            max_value = list01[0]
            for i in range(1, len(list01)):
                if max_value < list01[i]:
                    max_value = list01[i]
            print(max_value)


        4.  自定义排序算法
            list01 = [5, 65, 76, 87, 89, 9]

            第一个元素是最大值
            for i in range(1, len(list01)):
                if list01[0] < list01[i]:
                    list01[0], list01[i] = list01[i], list01[0]
            print(list01)
            # [89, 5, 65, 76, 87, 9]

            第二个元素是最大值
            for i in range(2, len(list01)):
                if list01[1] < list01[i]:
                    list01[1], list01[i] = list01[i], list01[1]
            print(list01)
            # [89, 87, 5, 65, 76, 9]

            第三个元素是最大值
            for i in range(3, len(list01)):
                if list01[2] < list01[i]:
                    list01[2], list01[i] = list01[i], list01[2]
            print(list01)

            最终！
            遍历
            for r in range(len(list01) - 1):  # 0 1 2
                取数据
                for i in range(r + 1, len(list01)):
                    做比较
                    if list01[r] < list01[i]:
                        替换
                        list01[r], list01[i] = list01[i], list01[r]
            print(list01)

"""

# list01 = [5, 65, 76, 87, 89, 9]
#
# for a in range(len(list01)):
#     for i in range(a, len(list01)):
#         if list01[a] < list01[i]:
#             list01[a], list01[i] = list01[i], list01[a]
# print(list01)

list01 = [5, 65, 76, 87, 89, 9]

for r in range(len(list01) - 1):    #减一是因为倒数第一的元素无需要在比一边，因为它已经是被比过一遍的了
    for i in range(r + 1, len(list01)): #这里对r加一是使后续与其比较的元素都与其错开一位
        if list01[r] < list01[i]:   #因为不错开一位会导致每一次内层循环开始都要先进行自己与自己的比较这没有意义
            list01[r], list01[i] = list01[i], list01[r] #进行位置互换即交替，注意绝不是替换
print(list01)








































