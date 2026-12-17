dict_xianggang={"region":"香港",
                "new":7,
                "current":171,
                "total":11531,
                "recovered":11155,
                "deaths":205
                }
dict_yunnan={"region":"云南",
             "new":2,
             "current":68,
             "total":301,
             "recovered":231,
             "deaths":2
             }
dict_guangdong={"region":"广东",
                "new":1,
                "current":40,
                "total":2290,
                "recovered":2242,
                "deaths":8
                }
#删除香港现有人数信息
del dict_xianggang["current"]
print(dict_xianggang)

#删除广东新增人数信息
del dict_guangdong["new"]
print(dict_guangdong)

#删除云南的新增和现有信息
del dict_yunnan["new"]
del dict_yunnan["current"]
print(dict_yunnan)

#在终端中打印香港字典的所有键(一行一个)
for key in dict_xianggang:
    print(key)

#在终端中打印云南字典的所有值(一行一个)
for value in dict_yunnan.values():
    print(value)

#在终端中打印广东字典的所有键和值(一行一个)
for x,y in dict_guangdong.items():
    print(x,y)

#在广东字典中查找值是40对应的键名称
for a,b in dict_guangdong.items():
    if b==40:
        print(a)













