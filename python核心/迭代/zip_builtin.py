"""
    zip
"""
list_name=["小明","小红","小华"]
list_room=[1,2,3]

for item in zip(list_name,list_room):
    print(item)

map = [
    [2, 0, 0, 2],
    [4, 2, 0, 2],
    [2, 4, 2, 4],
    [0, 4, 0, 4],
]
for item in zip(map[0],map[1],map[2],map[3]):
    print(item)

new_map = []
for item in zip(map[0],map[1],map[2],map[3]):
    new_map.append(list(item))
print(new_map)

new_map = []
for item in zip(*map):
    new_map.append(list(item))
print(new_map)

new_map = [list(item) for item in zip(*map)]
