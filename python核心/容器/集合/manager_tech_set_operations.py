dict_company = {
    "经理": {"曹操", "刘备", "孙权"},
    "技术": {"曹操", "刘备", "张飞", "关羽"}
}
#是经理也是技术的都有谁?
print(dict_company["经理"] & dict_company["技术"])
#是经理不是技术的都有谁?
print(dict_company["技术"] - dict_company["经理"])
#不是经理是技术的都有谁?
print(dict_company["经理"] - dict_company["技术"])
#身兼一职的都有谁?
print(dict_company["经理"] ^ dict_company["技术"])
#公司总共有多少人数?
print(len(dict_company["经理"] | dict_company["技术"]))