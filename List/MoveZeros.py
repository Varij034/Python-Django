my_list= [0,1,0,4,1,2,0,5]

i= my_list[0]
n = len(my_list)
for i in my_list :
    if(i == 0):
        my_list.remove(i)
        my_list.append(0)
print(my_list)