s={1,2,3,'Shubham'}
print(type(s))
print(s)
s.add(4)
s.remove("Shubham")
print(s)

print("It is a frozen Set so it can't be modified")
s1={1,11,111,1111}
f1=frozenset(s1)
print(type(f1))
print(f1)