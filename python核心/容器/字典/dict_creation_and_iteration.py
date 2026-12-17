"""
    列表：由一系列变量组成的可变序列容器。
    字典：由一系列键值对组成的可变散列容器。
"""

#创建
#--列表存储单一维度数据
list_names=["万雪梅","孙永鑫","张琪"]
list_age=[28,25,26]
list_sexs=["女","男","女"]
#---字典存储多个维度数据
dict_wxm={"name":"万雪梅","age":28,"sex":"女"}
#定位

#修改

#删除

#遍历
#获取所有的key
dict_wxm={"name":"万雪梅","age":28,"sex":"女"}
for key in dict_wxm:
    print(key)
#获取所有的value
dict_wxm={"name":"万雪梅","age":28,"sex":"女"}
for value in dict_wxm.values():
    print(value)

#获取所有的键与值
dict_wxm={"name":"万雪梅","age":28,"sex":"女"}
for item in dict_wxm.items():
    print(item)

dict_wxm={"name":"万雪梅","age":28,"sex":"女"}
for k,v in dict_wxm.items():
#    print(k,v)
    print(k)
    print(v)




list_name=[("万","雪梅"),["孙","永鑫"],"张琪"]
list_name = [("万", "雪梅"), ["孙", "永鑫"], "张琪"]
print(dict(list_name))












