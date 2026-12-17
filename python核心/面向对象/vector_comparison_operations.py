"""
-- 练习：创建列表，实现in、count、index、max、sort运算。
"""
class Vector2:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x==other.x and self.y==other.y

    def __lt__(self, other):
        return self.x < other.x

list01 = [
    Vector2(1,1),
    Vector2(2,2),
    Vector2(3,3),
    Vector2(4,4),
    Vector2(5,5),
]

if Vector2(1,1) in list01:
    print("对")

print(list01.count(Vector2(2,2)))

print(list01.index(Vector2(3, 3)))

max_value=max(list01)
print(max_value.__dict__)

list01.sort(reverse=True)
for item in list01:
    print(item.__dict__)