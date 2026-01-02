name = input("enter your name :")
marks = int(input("Enter your marks :"))
if marks >= 60:
    print(name,"you have scored good")
elif marks >=40:
    print(name,"you have pass")
else:
    print(name,"you have fail")