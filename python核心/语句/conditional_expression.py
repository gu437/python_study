"""
    条件表达式
        根据条件为变量赋值
"""

if input('请输入性别:') == '男':
    value = 1
else:
    value = 0

#必须是上面这样才能变成下面这样，固定的！

value = 1 if input('请输入性别:') == '男' else 0


