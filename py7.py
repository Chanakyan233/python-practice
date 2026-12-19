a=int(input())
b=int(input())
c=int(input())
if (a>b and b>c)or(c>b and b>a):
    print(b)
elif (a>c and c>b)or(c<b and c>a):
    print(c)
else:
    print(a)