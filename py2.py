t_s=int(input())
h=t_s//3600
m=(t_s%3600)//60
remaining_s=t_s%60
print(h,m,remaining_s)