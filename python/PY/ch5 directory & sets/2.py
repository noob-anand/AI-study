marks={
    "harry": 90,
    "rohan": 78,
    "skillf": 56
}
print("\n")

print(marks.items())

print("\n")
print(marks.keys())

print("\n")
print(marks.values())

marks.update({"leon": 98}) #add new key value pair
marks.update({"harry": 10}) #update the value of existing key
print("\n")
print(marks)

print("\n")
print(marks.get("harry"))

print("\n")
print(marks.get("leon"))

print("\n")
print(len(marks))


print("\n")
marks.clear() #clear the dictionary
print(marks)

print("\n")