d = {"varij" : "hello123"}
username= input("Enter the username: ")
password =input("Enter the password: ")

if username not in d.keys():
    print("Invalid")
if password not in d.values():
    print("Invalid")
else:
    print("Valid user")