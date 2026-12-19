for a in range(1,5):
    print(a)
for i in range(1,11,2):
    print(i)

print("List from Range:---")
l=list(range(0,10,2))
print(l)
print("Tuple from Range :----")
t=tuple(range(1,11,2))
print(t)

print("Tuple from List:-----")
list=[1,2,1.2,"Shubham"]
t1=tuple(list)
print(type(t1))
print(t1)

print("List from Tuple:---")
Ram=('Shubham Singh',2,2.12)
Shyam=list(Ram)
print(type(Shyam))
print(Shyam)

