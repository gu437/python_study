"""
    小结-异常处理
        语法：
            发送
                raise 错误类型（数据）
            接收
                try:
                    可能出错的代码
                except:
                    处理逻辑
"""
#接收错误消息
try:
    int(input("请输入："))
except:
    print()