#练习:根据下列文字，提取变量，使用字符串格式化打印信息
#湖北确诊67802人，治愈63326人，治愈率0.99
province=input("输入省份:")
sure=int(input("确诊人数:"))
number=int(input("治愈人数:"))
number_a=number/sure
print("%s确诊%s人，治愈%s人，治愈率%.2f"%(province,sure,number,number_a))
#70秒是01分零10秒
print("%s是%.2s分零%s秒"%(70,1,10))














