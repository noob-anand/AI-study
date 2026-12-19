# functions of lists

f= ["a",5,9.3,True]
print("\n")
print(type(f))

f.append("new item")
print("\n",f)

p=[3,1,4,2]

p.reverse()
print("\nReversed list:", p)

p.sort() 
print("\nSorted list:", p)

f.insert(2, "inserted item")
print("\nList after insertion:", f)

a=f.pop(2)
print("\nList after popping index 2:", f)
print("Popped item:", a)

p.remove(3)
print("\nList after removing 3:", p)

print("\n",sum(p))

print("\n")
