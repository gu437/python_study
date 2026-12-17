spave=" "
while True:
    number=int(input("请输入整数进行打印:"))
    print("$"*number)
    for number_a in range(number-2):
        print("$"+spave*(number-2)+"$")
    print("$"*number)
    print("输入q退出")
    if number=="q":
        break