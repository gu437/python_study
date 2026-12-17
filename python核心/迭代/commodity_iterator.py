"""
反推
class CommodityController:
    pass

controller = CommodityController()
controller.add_commodity("屠龙刀")
controller.add_commodity("倚天剑")
controller.add_commodity("芭比娃娃")

for item in controller:
    print(item)
"""
class StudentIterator:
    def __init__(self,data):
        self.data=data
        self.index=-1

    def __next__(self):
        if self.index==len(self.data)-1:
            raise StopIteration()
        self.index+=1
        return self.data[self.index]


class CommodityController:
    def __init__(self):
        self.list_commodity=[]

    def __iter__(self):
        return StudentIterator(self.list_commodity)


controller = CommodityController()
controller.list_commodity.append("屠龙刀")
controller.list_commodity.append("倚天剑")
controller.list_commodity.append("芭比娃娃")

# for item in controller:
#     print(item)
iterator=controller.__iter__()
while True:
    try:
        item = iterator.__next__()
        print(item)
    except StopIteration:
        break

