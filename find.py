s=input("Enter the sentence:-")
p=s.find("Shubham")#finding first occurance
print(p)
print(s.rfind("Shubham"))#finding last occurance
print(s.find("Shubham",10,len(s)))#finding from a specific to specific position