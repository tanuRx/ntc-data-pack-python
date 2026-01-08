# To check whether a number is prime or not.
# num=11
# if num<=1:
#     print("not Prime Number")
# else:
#     for i in range(2,num):
#         if num%i==0:
#             print("not prime number")
#             break
#     else:
#         print(f"{num} is Prime number")


# range 1-30


for num in range(2,31):
    for i in range(2,num):
        if num%i==0:
            break
    else:
        print(num,end="\t")







              
