num=int(input("Enter the number:-"))
p=num
rev=0
while(num!=0):
    r=num%10
    rev=rev*10+r
    num=num//10
print("Reverse of",p,"=",rev)  
 