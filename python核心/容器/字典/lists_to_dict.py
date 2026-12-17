list_name=["张无忌","赵敏","周芷若"]
list_room = [101, 102, 103]
dict_result = {}
for i in range(len(list_name)):
    key = list_name[i]
    value = list_room[i]
    dict_result[key] = value
print(dict_result)
#===================================================
name=["张无忌","赵敏","周芷若"]
number=[10,102,103]
dict_room={number[i]:name[i] for i in range(len(name))}
print(dict_room)
dict_room={name[i]:number[i] for i in range(len(name))}
print(dict_room)
































