#1. palindrome number 

# n=int(input())
# original=n
# rev=0
# while n>0:
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# if original==rev:
#     print("Palindrome")
# else:
#     print(" not palindrome")


#2 armstrong

# n=int(input())
# st=str(n)
# leg=len(st)
# res=0
# for i in st:
#     res=res+int(i)**leg
# if res==n:
#     print("Armstrong")
# else:
#     print("not Armstrong")
# original=n
# total=0
# power=len(str(n))
# while n>0:
#     digit=n%10
#     total=total+digit ** power
#     n=n//10
# if original==total:
#     print("armstrong")
# else:
#     print("not armstrong")

#3.strong number---sum of individual factorials is equal to given input


# n=int(input())
# total=0
# for num in str(n):
#     num=int(num)
#     fact=1
#     for i in range(1,num+1):
#         fact=fact*i
#     total=fact+total
# if total==n:
#     print("true")
# else:
#     print("false")

# n=int(input())
# total=0
# original=n
# while n>0:
#     digit=n%10
#     fact=1
#     for i in range(1, digit+1):
        
#         fact=fact*i
#     total=total+fact
#     n=n//10
# if total==original:
#     print("strong")
# else:
#     print("not strong")



#4. perfect number-----sum of positive divisiors is eql to input


# n=int(input())
# total=0
# for i in range(1,n):
#     if n%i==0:
#         total=total+i
# if(total==n):
#     print("perfect number")
# else:
#     print("not perfect number")




#5. harshad number----sum of digits divisible by original

# n= int(input())
# sum=0
# for i in str(n):
#     sum+=int(i)
# if n%sum==0:
#     print("harshad number")
# else:
#     print("not harshad number")


n=int(input())
original=n
total=0
while n>0:
    digit=n%10
    total=total+digit
    n=n//10
if original%total==0:
    print("harshad number")
else:
    print("not harshad number")


    
