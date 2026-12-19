f = open(r"E:\code\py\PY\ch9 File IO\file.txt")

# lines = f.readlines()
# print(lines)

line = f.readline()
while(line!=""):
    print(line)
    line = f.readline()

f.close()