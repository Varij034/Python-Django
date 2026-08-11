lst = [ -1, 5 , 5 , -2 ,3]

for i in range(len(lst)):
    if lst[i] < 0:
        lst[i] = 0
print(lst)