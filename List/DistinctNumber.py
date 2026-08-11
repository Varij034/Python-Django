# a list contains distinct nums from 1 ton find the missing no without using n

lst = [0,1,5,3,6,4]
lst.sort
n = len(lst)
element = None
for i in range (n):
    if i != lst[i]:
        element=i
        break;

print(element)