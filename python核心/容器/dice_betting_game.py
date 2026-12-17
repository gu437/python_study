import random
from random import betavariate

# initial=10000
# a_number=0
# b_number=0
# while True:
#     print("当前身家：" + str(initial))
#     number=int(input("少侠请下注："))
#
#     a_number = random.randint(1, 6)
#     b_number = random.randint(1, 6)
#
#     if number>initial:
#         print("超出了你的身价，请重新投注。")
#
#     elif number<=initial:
#         if a_number>b_number:
#             print("你摇出了"+str(a_number)+"庄家摇出了"+str(b_number))
#             initial+=number
#             print("恭喜啦，你赌赢了，继续赌下去早晚会输光，身家还剩"+str(initial))
#         elif a_number==b_number:
#             print("你摇出了" + str(a_number) + "庄家摇出了" + str(b_number))
#             print("打平了，少侠，再来一局?")
#         elif a_number<b_number:
#             print("你摇出了" + str(a_number) + "庄家摇出了" + str(b_number))
#             initial -= number
#             print("少侠你输了，身家还剩"+str(initial))
#         if initial==0:
#             print("哈哈哈，少侠你已经破产了，无资格进行游戏！")
#             break

#===============================================================================
money=10000
while money>0:
    bet=int(input("少侠请下注："))
    if bet>money:
        print("超出了你的身家，请重新投注。")
        continue
    dealer=random.randint(1,6)
    player=random.randint(1,6)
    print(f"你摇出了{player}点，庄家摇出了{dealer}点")
    if dealer>player:
        money-=bet
        print("少侠，你输了，身家还剩"+str(money))
    elif dealer<player:
        money+=bet
        print("恭喜，你赢了，继续赌下去早晚会输光的，身家还剩"+str(money))
    else:
        print("打平了，少侠，再来一局？")
print("哈哈哈，少侠你已经破产了，无资格进行游戏！")








































