"""
    生成器思想
        传统思想：使用return返回容器
        生成器思想：使用yield返回元素

    结论
        函数有单个结果：
            传统思想-使用return返回容器
        函数有多个结果
            生成器思想-使用yield返回元素
"""
#传统思想
list01=[23,43,13,45,3,45,12,21,1]

#创建函数，在列表中查找大于10的所有数据
#传统思想：创建容器存储所有结果
#缺点：占用内存太多
def find_all_gt_10():
    result = []
    for item in list01:
        if item > 10:
            result.append(item)
    return result

data = find_all_gt_10()
for item in data:
    print(item)


#生成器思想：几乎不占内存
def find_all_gt_10():
    for item in list01:
        if item > 10:
            yield  item


data = find_all_gt_10()
for item in data:
    print(item)