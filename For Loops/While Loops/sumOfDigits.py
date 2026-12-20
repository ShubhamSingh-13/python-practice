'''num=int(input("Enter the number:-"))
c=num
i=1
sum=0
while(num!=0):
    p=num%10
    sum=sum+p
    num=num//10
print("Sum of Digits of",c,"=",sum)   '''

num=int(input("Enter the Number:-"))
sum=0
m=num
while(num!=0):
    p=num%10
    fact=i=1
    while (i<=p):        
        fact=fact*i
        i=i+1
    sum=sum+fact
    num=num//10    
if(sum==m):
    print("Strong Number") 
else:
    print("Not")       
