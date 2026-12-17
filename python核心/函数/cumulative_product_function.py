"""
    定义函数，实现数值累乘
"""
def cumulative_product_of_values(*args):
    result=1
    for item in args:
        result*=item
    return result
number=cumulative_product_of_values(12,34,32,45,2234,13)
print(number)






































