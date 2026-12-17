#适合面向过程
import module_exercise

a= module_exercise.data
print(a)
module_exercise.func01()
b= module_exercise.MyClass()
b.func02()
b.func03()


#适合面向对象
from day01.exercise01.module_exercise import *
print(data)
func01()
m=MyClass()
m.func02()
m.func03()
