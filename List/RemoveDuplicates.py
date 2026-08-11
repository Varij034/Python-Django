lst = [0 ,1 , 2 , 2  , 7  , 5]
new_lst = []

for item in lst:
    if item not in new_lst:
        new_lst.append(item)

print(new_lst)