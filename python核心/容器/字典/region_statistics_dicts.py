"""
    地区
    新增
    现有
    累计
    治愈
    死亡
region
new
current
total
recovered
deaths
"""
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
print(dict_xianggang["current"])
print(dict_yunnan["new"],dict_yunnan["current"])
print(dict_guangdong["new"]+1)




















