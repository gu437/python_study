"""
    代码格式
"""
# ------------定义函数------------
def attack_repeat(count):
    for i in range(count):
        attack_single()

def attack_single():
    print("直拳")
    print("摆拳")
    print("勾拳")
    return "OK"

# ------------调用函数------------
result=attack_repeat(2)
print(result)

#这里就存在一个返回值的问题，attack_single()函数中的return返回值是返回给
#attack_repeat()函数的，而不是直接返回给调用处的，返回值始终只是返回给他的
#上一级，而调用处接收到的返回值只能是attack_repeat()函数返回给他的，但此时
#attack_repeat()函数并无返回值，所以调用出接收不到任何返回值

#修改为如下代码，也解决逻辑问题
def attack_repeat(count):
    list_datas = []
    for i in range(count):
        data = attack_single()
        list_datas.append(data)
    return list_datas


def attack_single():
    print("直拳")
    print("摆拳")
    print("勾拳")
    return "OK"


# ------------调用函数------------
result = attack_repeat(2)
print(result)

















