num=int(input("Enter the number:-"))
i=1
l=[]
print("Factors of",num,":-")
while(i<=num):
    if(num%i==0):
       l.append(i)  
    i=i+1
print(l)    


    
