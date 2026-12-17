dict01 = {
    "于谦": ["抽烟", "喝酒", "烫头"],
    "郭德纲": ["说", "学", "逗", "唱"],
}

#打印于谦的所有爱好（一行一个）
#for i in range(len(dict01["于谦"])):
for a,b in dict01.items():
    if a=="于谦":
        for i in b:
            print(i)

# for item in dict01["于谦"]:
#     print(item)
print("============================")
#计算郭德纲所有爱好数量
for a, b in dict01.items():
    if a == "郭德纲":
        print(len(b))
print("============================")
#打印所有人（一行一个）
for a, b in dict01.items():
        print(a)
print("============================")
#打印所有爱好（一行一个）
for a,b in dict01.items():
    for i in range(len(b)):
        print(b[i])
print("============================")












