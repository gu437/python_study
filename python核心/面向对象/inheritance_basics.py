"""
    继承
        财产:钱不用儿子挣,但是可以直接花
        编程:代码不用子类写,但是可以直接用
"""
import xxsubtype


#适用性“多个类型，代码上有共性且概念上统一（"都是一种"）

class Student:
    def play(self):
        print("在玩耍")

    def say(self):
        print("在讲话")

class Teacher:
    def teach(self):
        print("在教学")

    def say(self):
        print("在讲话")

#父类体现共性
#子类体现个性

#关系判定
isinstance( xx,yy)
#xx(对象)是一种yy(类型)

issubclass(xx,yy)
#xx(类型)是一种yy(类型)

type(xx) == yy
#xx对象的类型是yy（类型）






















