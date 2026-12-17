print("""
汇率转换器
""")
# 所有的软件大体上都可以分为一下三步
# 获取数据
usd = float(input('请输入美元：'))
# 逻辑计算
cny = usd * 6.77
# 显示结果
print(str(usd) + '美元=' + str(cny) + '人民币')
