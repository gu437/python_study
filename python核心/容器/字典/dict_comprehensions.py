"""
    字典推导式
"""


dict_result = {}
for number in range(10):
    dict_result[number] = number ** 2
print(dict_result)

#字典推导式
dict_result={number:number ** 2 for number in range(10)}
print(dict_result)





