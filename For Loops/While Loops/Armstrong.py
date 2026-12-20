num=int(input("Enter the number:-"))
a=num
sum=0
while(num!=0):
    r=num%10
    cube=r*r*r
    sum=sum+cube
    num=num//10
if(a==sum):
    print("Armstrong")
else:
    print("Not")    