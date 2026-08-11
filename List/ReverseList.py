lst = [ 1, 2 , 3 ,4, 5]
newlst =[]
for item in lst[::-1]:
    newlst.append(item)

print(newlst)

newlst.sort

min = newlst[0]
max= newlst[-1]

print("Max Element",max)
print("Min element",min)