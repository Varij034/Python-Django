d={1:31 ,3 : 31 , 4 : 30 , 5 : 31 ,6 : 30 , 7 : 31 , 8 : 31 , 9 : 30 , 10 : 31 , 11 : 30 , 12 :30 }
date = int(input("Enter the date:"))
month = int(input("Enter the month:"))
year = int(input("Enter the year:"))

if date > 0 and date <= 31:
    print("Date is valid")
else:
    print("Date is invalid")

if month > 0 and month < 13:
    print("Month is valid")
else:
    print("Month is invalid")

if year >0 :
    print("Year is valid")
else:
    print("Year is invalid")

if year % 400 == 0 or year % 4 ==0 and year % 100 !=0:
    leapyear =True
    d[2] = 29
else:
    print("Not a Leap Year")
    leapyear = False
    d[2] = 28

print(date,"-",month,"-",year)

if date>d[month]:
    print("Date is valid")
else:
    print("Date is invalid")
    