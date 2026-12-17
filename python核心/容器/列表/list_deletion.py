"""
    list列表
"""

#删除
list_names=["石奇","徐洋涛","张琪"]
#根据元素删除
if "琪琪" in list_names:
    list_names.remove("张琪")  #使用remove进行删除元素，如果元素不存在则会直接报错

#根据定位删除
del list_names[0],list_names[:] #del支持一行进行多个操作
#del list_names[:]
print(list_names)

























































