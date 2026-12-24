# import math
# frac1="7/30"
# frac2="11/42"
# a,b=map(int,frac1.split("/"))
# c,d=map(int,(frac2.split("/")))
# num=((a*d)+(b*c))
# den=(b*d)
# gcd=math.gcd(num,den)
# num=num//gcd
# den=den//gcd

# print(str(num)+"/"+str(den))

n=int(input())
count=0
for i in range(1,n+1):
    if(n%i==0):
        count+=1
print(count)