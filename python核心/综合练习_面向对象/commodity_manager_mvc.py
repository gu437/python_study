# 练习：创建商品信息管理系统
# 以需求为导向
#    view: 录入信息
#    model: 包装信息(商品名称, 单价, 编号)
#    controller: 编号, 追加

#数据模型类
class CommodityModel:
    #可以理解为创建一个背包，后续调用可以向这个背包里面装入，将数据打包
    def __init__(self, name="", price=0, cid=0):
        self.name = name
        self.price = price
        self.cid=cid


#============================================================================
#界面视图类

class CommodityView:
    #用来输入输出
    def __init__(self):
        self.implement = CommodityController()
        #调用创建的背包，为后续打包数据做初始化

#---------------------------------------------------------------------------------
#在前端展示介绍信息
    def show_menu(self):
        print("（1）录入商品信息")
        print("（2）展示商品信息")
        print("（3）删除商品信息")
        print("（4）修改商品信息")

#-------------------------------------------------------------------------------------
#根据用户的输入来确定输出什么（在此处即调用哪个函数）
    def select_menu(self):
        choose = input("请输入菜单功能序号：")
        if choose == "1":
            self.input_commodity_info()
        elif choose=="2":
            self.dislay_commoddity()
        elif choose=="3":
            self.delete_commodity()
        elif choose=="4":
            self.edit_product_information()


#----------------------------------------------------------------------------------
#录入商品信息
    def input_commodity_info(self):
        cody=CommodityModel()
        #先调用这个背包，为后续打包数据做初始化
        cody.name=input("请输入商品名称：")
        cody.price=int(input("请输入商品价格："))
        #此时数据已被打包进cody
        self.implement.enter_product_information(cody)
        #数据已经被打包，但此时的类只负责输入输出，录入的操作需要调用逻辑控制类来操作，此处就是带着已经被打包的数据去找逻辑控制类来进行下一步的操作

#----------------------------------------------------------------------------------
#展示商品信息
    def dislay_commoddity(self):
        for item in self.implement.commodity_list:
        #在当前类中的构造函数中存在实例变量self.implement 赋值 CommodityController()，所以此处就是
        #遍历CommodityController()中commodity_list列表对象(注意此时不是遍历列表中的元素而是以列表为单位进行遍历因为此时列表为对象)
            print(f"编号为{item.cid}，商品名称{item.name}，价格{item.price}")
            #打印列表中的各个属性

#----------------------------------------------------------------------------------
#展示删除商品信息结果
    def delete_commodity(self):
        com=int(input("请输入商品编号："))
        #在此处以商品编号确定删除信息，因为商品编号是唯一的
        if self.implement.delete_product(com):
        #接下来具体的删除操作交给逻辑控制类，将用户输入的商品编号传过去依次为删除依据
        #且此时存在if判断，若调用方法返回True输出删除成功，若返回False则输出删除失败
            print("删除成功")
        else:
            print("删除失败")

#----------------------------------------------------------------------------------
#接收更改的新商品信息
    def edit_product_information(self):
        edit=CommodityModel()
        #此时进行打包初始化，注意！！！这里是创建了一个新的背包，不是录入的那个背包
        edit.cid=int(input("请输入商品编号："))
        edit.name=input("请输入商品名称：")
        edit.price=int(input("请输入商品价格："))
        #将要改为的信息都加入背包
        if self.implement.edit_product(edit):
            # 接下来具体的修改操作交给逻辑控制类，将用户输入的商品编号传过去依次为修改依据
            # 且此时存在if判断，若调用方法返回True输出已经成功修改，若返回False则输出未能成功修改
            print("已经成功修改")
        else:
            print("未能成功修改")


#==========================================================================================
#逻辑控制类

class CommodityController:
    def __init__(self):
        self.commodity_list=[]
        self.start_id=1001
    #类被调用会自动被加载

#----------------------------------------------------------------------------------------------
#录入
    def enter_product_information(self,codys):
        #首先形参需要设置一个用来接收传过来打包的数据，此处即codys
        codys.cid=self.start_id
        #因为调用类会自动加载类中的构造函数即__init__，所以此时self.start_id就是1001，codys.cid的意思就是
        #我们打包过来的数据中的cid属性，该属性此时为空因为在此之前我们也没有对其进行赋值，但此处就是
        #将self.start_id赋值给了我们打包过来数据中的cid数据
        self.start_id+=1
        #让该类构造函数中的self.start_id自增1，以满足cid的唯一性
        self.commodity_list.append(codys)
        #现在打包过来的数据已经全了，现在向self.commodity_list列表中通过append中添加了我们打包的数据

#-----------------------------------------------------------------------------------------
#删除
    def delete_product(self,com):
        #在形参中设置接送传来的删除依据信息
        for i in range(len(self.commodity_list)):
        #首先通过len()确定此时有几个列表对象，再通过range()来确定后续引用位置，这样即能确保无遗漏又可以顺带获得索引位置
            if self.commodity_list[i].cid==com:
            #以传过来的商品编号为删除依据，若每一个列表的中的cid等于传来的cid则他就是需要被删除的
                del self.commodity_list[i]
                #通过了if判断则此时的列表就是需要被删除的，则根据索引直接进行删除
                return True
                #能执行到这一步说明成功执行了删除语句，返回调用方True，让前端出现执行效果
        return False
        #能执行到这一步说明没有成功执行删除语句，返回调用方False，让前端出现执行效果

#------------------------------------------------------------------------------------
#修改
    def edit_product(self,edit):
    #在形参中设置接收传来的要修改为的数据
        for item in self.commodity_list:
        #直接将列表逐一赋值给item
            if item.cid==edit.cid:
            #如果此时列表中的cid与接收的cid相等则该列表就是需要被修改的
                #item.name == edit.name
                #item.price == edit.price
                item.__dict__=edit.__dict__
                #直接进行数据替换
                return True
                #能执行到这一步说明成功执行了修改，返回调用方True，让前端出现执行效果
        return False
        #能执行到这一步说明未能成功执行修改，返回调用方True，让前端出现执行效果


#==========================入口====================================
menu=CommodityView()
#创建操作对象
while True:
    menu.show_menu()
    #调用menu对象的show_menu方法
    menu.select_menu()
    #调用menu对象的select_menu方法

