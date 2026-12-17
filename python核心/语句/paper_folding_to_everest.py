"""
    在终端中循环录入5个成绩，最后打印平均成绩(总成绩除以人数)
"""
# initial=0
# initial_score=0
# total=int(input('请输入总人数:'))
# while initial < total:
#     initial_score+=int(input('请输入成绩:'))
#     initial+=1
# print('平均分为:'+str(initial_score/initial))

"""
一张纸的厚度是0.01毫米
请计算，对折多少次超过珠穆朗玛峰(8844.43米)
思路:
数据:厚度、高度、次数
算法:厚度*=2 次数+=1
"""
initial=0
initial_score=0.01/1000
while initial_score<8844.43:
    initial_score*=2
    initial+=1
print(initial)







































