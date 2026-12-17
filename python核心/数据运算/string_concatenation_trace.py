"""
画出下列代码内存图，说出终端显示结果
name_of_beijing, region="北京","市"
name_of_beijing_region = name_of_beijing + region
region ="省"
print (name_of_beijing_region) # ?
del name_of_beijing
print(name_of_beijing_region) # ?
"""

name_of_beijing, region="北京","市"#创建两变量两数据

name_of_beijing_region = name_of_beijing + region#创建1个变量关联相加产生的新数据

region ="省"#修改之前变量，

print (name_of_beijing_region) # ? 不影响当前变量，因为此时调用的变量还是未被修改时的
#北京市
del name_of_beijing#变量name_of_beijing引用计数归0，被销毁

print(name_of_beijing_region) # ?同样不影响当前变量，因为此时调用的变量还是未被修改时的
#北京市