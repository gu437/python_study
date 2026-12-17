"""
    实例成员
        实例变量：用于表达不同个体的不同数据
            对象.变量

        实例方法（函数）：用来操作实例变量
            创建
            def 方法名(self,参数):
                ……

            调用
            对象.方法名(数据)

"""
class Wife:
    def __init__(self, name=""):
        # 创建实例变量：每个对象都存储一份
        self.name = name

    #创建实例方法
    def work(self):
        print("在工作")


jian_ning = Wife("建宁")
# 修改实例变量
jian_ning.name = "公主"
# 读取实例变量
print(jian_ning.name)
# 内置实例变量:
print(jian_ning.__dict__)

#=====================================

"""
class Wife:
    pass

jian_ning = Wife()
# 创建实例变量
jian_ning.name = "公主"
# 修改实例变量
jian_ning.name = "建宁公主"
# 读取实例变量
print(jian_ning.name)
"""
# 建议将创建实例变量的代码放在类中


"""
class Wife:
    def set_name(self, name):
        self.name = name  # 创建实例变量
"""
# 建议将创建实例变量的代码放在__init__中



































