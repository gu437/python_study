"""
练习1:在终端中输入一个疫情确诊人数再录入一个治愈人数，打印治愈比例
格式:治愈比例为xx%
效果:
请输入确诊人数:500
请输入治愈人数:495
治愈比例为99.0%
"""
# confirmed=int(input('请输入确诊人数:'))
# cure=int(input('请输入治愈人数:'))
# proportion=cure/confirmed*100
# print('治愈比例为:'+str(proportion)+'%')
# #===============================================

# """
# 练习2:古代的秤，一斤十六两。在终端中获取两，计算几斤零几两。
# 效果:
# 请输入总两数:100
# 结果为:6斤4两
# """
# weight_1=int(input('请输入总两数:'))
# result_1=weight_1//16
# result_2=weight_1%16
# print('结果为:'+str(result_1)+'斤'+str(result_2)+'两')

# =====================================================
# """
# 匀变速直线运动的速度与位移公式:
# 位移=初速度x时间+加速度*时间的平方/2
# 已知(在终端中录入):位移、时间、初速度
# 计算:加速度
# 效果:
# 请输入距离:100
# 请输入初速度:6
# 请输入时间:10
# 加速度是:0.8
# 加速度=位移-初速度x时间*2/时间的平方
# """
# distance=float(input('请输入位移:'))
# initial_velocity=float(input('请输入初速度:'))
# time_1=float(input('请输入时间:'))
# a=((distance-initial_velocity*time_1)*2)/(time_1**2)
# print('加速度是:'+str(a))

"""
练习:在终端中输入一个四位整数，计算每位相加和。
例如:录入1234，打印1+2+3+4结果
效果:
请输入四位整数:1234
结果是:10
"""
# integer = int(input('请输入四位整数:')) #1234
# integer_1 = integer % 10 #4
# remove_1=integer//10    #123
# integer_2 = remove_1 % 10   #3
# remove_2=remove_1//10  #12
# integer_3 = remove_2 % 10   #2
# remove_3=remove_2//10 #1
# integer_4 = remove_3 % 10
#
# print(integer_1+integer_2+integer_3+integer_4)
#-------------------------------------------------------------

number= int(input('请输入四位整数:'))
result=number % 10  #个位
result+=number//10%10    #十位
result+=number//100%10   #百位
result+=number//1000   #千位
print(result)
