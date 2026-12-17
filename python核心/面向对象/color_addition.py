"""
    创建颜色类，数据包含r、g、b、a，实现颜色对象相加。
"""
class Color:
    def __init__(self,r=0,g=0,b=0,a=0):
        self.r=r
        self.g=g
        self.b=b
        self.a=a

    def __add__(self, other):
        r=self.r+other.r
        g=self.g+other.g
        b=self.b+other.b
        a=self.a +other.a
        return Color(r,g,b,a)

tone01=Color(1,2,3,4)
tone02=Color(1,2,3,4)
tone=tone01+tone02
print(tone.__dict__)