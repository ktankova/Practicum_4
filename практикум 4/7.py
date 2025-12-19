num = list(map( int, input().split()))
x1=num[0]
x2=num[1]
x3=num[2]
if x1>=x2 and x1>=x3:
    print(x1)
elif x2>=x1 and x2>=x3:
    print(x2)
else:
    print(x3)