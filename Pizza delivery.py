print("welcome to pizza delivery")
size=input("enter the size of pizza s,m or l")
pepproni=input("do you want pepproni on pizza y or n")
cheese = input("do you want cheese on pizza y or n")
bill = 0
s = 15
m=20
l=25

if size == "s":
    bill+=s
elif size == "m":
    bill+=m
elif size == "l":
    bill+=l
else:
    print("entered a wrong input")
if pepproni =="y":
   if size =="s":
       bill+=2
   else:
       bill+=3
elif pepproni =="n":
        print("you added no ")
if cheese == "y":
        bill+=1
        print(bill)
elif cheese == "n":
        print(bill)
