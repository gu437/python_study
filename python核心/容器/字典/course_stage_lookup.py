"""
通过字典改写以下代码
number = input("请输入数字：")
if number == "1":
    print("Python语言核心编程")
elif number == "2":
    print("Python高级软件技术")
elif number == "3":
    print("Web 全栈")
elif number == "4":
    print("项目实战")
elif number == "5":
    print("数据分析、人工智能")
"""
dict_initial={1:"Python语言核心编程",
              2:"Python高级软件技术",
              3:"Web 全栈",
              4:"项目实战",
              5:"数据分析、人工智能"
              }
number = int(input("请输入数字："))

if number not in [1,2,3,4,5]:
    print("请输入数字1-5")
else:
    print(dict_initial[number])







