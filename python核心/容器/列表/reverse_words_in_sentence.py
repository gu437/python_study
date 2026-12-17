"""
    练习：将下列英文语句按照单词进行翻转
    The quiet hum of the city at dawn always feels like a secret shared between strangers
"""

#initial=[]

sentence="The quiet hum of the city at dawn always feels like a secret shared between strangers"

words=sentence.split(" ")

# for i in range(len(words)-1,-1,-1):
#     initial.append(words[i])

words=" ".join(words[::-1])

# initial=" ".join(initial)

print(words)






















