s=input("Enter the Sentence:-")
m=s.split()
l=[]
for word in m:
    l.append(word[::-1])
x=" ".join(l)
print(x)    