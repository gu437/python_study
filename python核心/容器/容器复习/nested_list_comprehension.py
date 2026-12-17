"""
    列表推导式嵌套
"""
# list01 = ["香蕉", "苹果", "哈密瓜"]
# list02 = ["雪碧", "牛奶", "咖啡", "果汁"]
# list_new=[]
# for r in list01:
#     for c in list02:
#         list_new.append((r,c))
# print(list_new)
#
# #列表推导式嵌套
# list_new=[(r,c) for r in list01 for c in list02]
# print(list_new)
#
# # 请排列出2个色子range(1,7)的所有组合
# list_a=[]
# for a in range(1,7):
#     for b in range(1,7):
#         list_a.append((a,b))
# print(list_a)
#
# list_b=[(a,b) for a in range(1,7) for b in range(1,7)]
# print(list_b)


# 请排列出3个色子range(1,7)的所有组合
list_a=[]
for a in range(1,7):
    for b in range(1,7):
        for c in range(1, 7):
            list_a.append((a,b,c))
print(list_a)



































