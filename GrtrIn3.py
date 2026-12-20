a=int(input("Enter first Number:-"))
b=int (input("Enter Second Number"))
c=int(input("Enter third Number:-"))
if(a>b and a>c):
    print("First Number =",a,"is Greater")
else:
    if(b>c):
        print("Second Number =",b,"is Greater")
    else:
        print("Third Number =",c,"is Greater")