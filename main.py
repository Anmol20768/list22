num=[57,68,22,8,35,7]
print(num)
sum=0

for i in num:
    sum += i

aver=sum/len(num)
print(aver)
print(sum)

num.sort()
print("smallest", num[0])
print("largest", num[-1])