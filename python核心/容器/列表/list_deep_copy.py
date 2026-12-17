"""
    深拷贝
"""
import  copy

list01=[10,[20,30,40]]
list02=copy.deepcopy(list01)
list02[0]=100#修改第一层，
list02[1][0]=200#修改深层
print(list01)







































