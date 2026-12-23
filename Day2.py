

#1.Replace all zeroes with ones

# n=int(input())
# res=""
# res=""
# for i in str(n):
#     if i=='0':
#         res+='1'
#     else:
#         res+=i
# print(res)



"""mathematical approach """
# while n>0:
#     digit=n%10
#     if digit == 0:
#         res+='1'
#     else:
#         res+=str(digit)
#     n=n//10
# print(res[::-1])



"""2.sum of all digits """
# n=int(input())
# sum=0
# for i in str(n):
#     sum+=int(i)
# print(sum)


# n=int(input())
# sum=0
# while n>0:
#     digit=n%10
#     sum=sum+digit
#     n=n//10
# print(sum)



"""3.Check if the given longest number(string) is divisible by 9 or not"""

# n="58307142968531476291"
# sum=0
# for i in n:
#     sum+=int(i)
# if sum%9==0:
#     print("true")
# else:
#     print("false")


"""4.GCD of two numbers"""

# a=48
# b=18
# c=[]
# d=[]
# res=[]
# for i in range(1,a):
#     if(a%i==0):
#         c.append(i)
# for j in range(1,b):
#     if(b%j==0):
#         d.append(j)
# for char in c:
#     if char in d:
#         res.append(char)
# print(max(res))



"""Euclidean approach """
# a=48
# b=18
# while b!=0:
#     a,b=b,a%b
# print(a)

"""5.Lcm of two numbers"""

# a=14
# b=8
# x=a
# y=b
# while b!=0:
#     a,b=b,a%b
# gcd=a
# lcm=((x*y)//gcd)
# print(lcm)

a="7/30"
b="11/42"
c=int(a)+int(b)
print(c)