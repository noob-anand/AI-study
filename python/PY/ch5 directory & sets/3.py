#SETS
s={1,2,4,5,1,4,3,2,5}
#Always give in sorted order automatically removes duplicates and it is unordered collection of data
print("\n")
print(type(s))

print("\n")
print(s)

print("\n")
s.add(6) #add new element in set
s.add(6)
s.add(6)
s.add(6)
s.add(6)
print(s)
print("\n")

s.add('10')
s.add(10.0)
s.add(10)

s.remove(3) #remove element from set
print(s)
print("\n")

s.pop() #remove random element from set
print(s)
print("\n")



