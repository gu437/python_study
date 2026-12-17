"""
练习2：定义函数,根据总两数,计算几斤零几两:
提示：使用容器包装需要返回的多个数据
    total_liang = int(input("请输入两:"))
    jin = total_liang // 16
    liang = total_liang % 16
    print(str(jin) + "斤零" + str(liang) + "两")
"""
# total_liang = int(input("请输入两:"))
# jin = total_liang // 16
# liang = total_liang % 16
# print(str(jin) + "斤零" + str(liang) + "两")

def calculate_the_weight_in_jin_and_liang(total_liang):
    """
    计算几斤几两
    :param total_liang: int类型 总两数
    :return:    tuple类型 (斤，两)
    """
    jin = total_liang // 16
    liang = total_liang % 16
    #return (jin,liang)
    return jin,liang

number01,number02=calculate_the_weight_in_jin_and_liang(int(input("请输入两:")))
print(str(number01) + "斤零" + str(number02) + "两")



































