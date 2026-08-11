tup = (1,2,7,4,2,5,6,8,7,5,2,1,9,3)
lst = list(tup)
Uniquelst = []
Commonlst = []

for item in lst:
    if item not in  Uniquelst:
        Uniquelst.append(item)
    else:
        if item not in  Commonlst:
            Commonlst.append(item) 
        
for item in Commonlst:
    if item in Uniquelst:
        Uniquelst.remove(item)

sortlist = Uniquelst
sortlist.sort()
SecLar = sortlist[-2]
SecSmall = sortlist[1]

UniqueTup = tuple(Uniquelst)
CommonTup = tuple(Commonlst)

for item in tup:
    frequency = tup.count(item)
    print(item,"-",frequency)

print(Uniquelst)
print(Commonlst)
print(SecLar)
print(SecSmall)