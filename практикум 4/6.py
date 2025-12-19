x=input()
x1,x2=x.split(';')
x1=int(x1)
x2=int(x2)
if x1>x2:
    print('1')
elif x1<x2:
    print('2')
else:
    print('0')