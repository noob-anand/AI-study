import random
c=random.randint(1,3)
if c==1:
    a='snake'
elif c==2:
    a='water'
else:
    a='gun'
b=input('enter your choice: ')

if(a==b):
    print('tie')
elif(a=='snake' and b=='water'):
    print('you win')
elif(a=='water' and b=='gun'):
    print('you win')
elif(a=='gun' and b=='snake'):
    print('you win')
else:
    print('you lose')
 