"""
    if真值表达式
        在if判断中，只要变量不是“空、零、None、False”(注意input接受的数据默认转换为字符串类型此时就算输入None也是有值)，就为 True。
"""
if 1:
    print('trae')

else:
    print('false')

# 此处的的1会被自动的转换为布尔类型，即bool(1)
"""
整数里面只有0为false

小数里面只有0.0为false

字符串里面只有空字符串为false   不是空格就是什么也没有
"""

contene=input('请输入内容:')
#if contene != '':     #不等于空
if contene:            #有值
    print(contene)
else:
    print('没有输入内容')

#所以接受的数据没有进行多余的操作在此处会自动嵌套bool()判断命题真假

















