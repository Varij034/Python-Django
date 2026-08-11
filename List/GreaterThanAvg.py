lst = [ 1, 2 , 3 ,4, 5 , 7 , 4]
total = sum(lst)
avg = total / len(lst)
print(avg)
count = 0
n = len(lst)
for i in range(n):
    if lst[i] > avg :
        count = count +1

print(count)