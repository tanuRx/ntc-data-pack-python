
# recharge system
# # while True:
#     print("Menu")
#     print ("1.Check Balance")
#     print("2.Exit")          
#     chk=int(input("ENTER A CHOICE"))
#     if chk==1:
#         print("Your balance is Rs.150.00")
#     elif chk==2:
#         print("exit")
#         break
#     else:
#         print("invalid choice") 
# 

# write a python program using while True that displays the ATM menu repeatedly. The program should terminates only when the user selects Exit.
#ATM system
# while True:
#     print("1.check Balance")
#     print("2.withdraw Money")
#     print("3.deposit money")
#     print("4.exit")
#     chk=int(input("enter a choice"))
#     if chk==1:
#         print("your balance is Rs.15000")
#     elif chk==2:
#         print("your withdraw money is Rs.2000")
#     elif chk==3:
#         print("your deposited money is Rs.7000")
#     elif chk==4:
#         print("exit") 
#         break
#     else:
#         print("invalid choice")


#write a python program to count the digit in a number.
# number=12345
# count=0
# i=0
# while i<number:
#     count+=1
#     number=number//10
# print(count)  


# write a python to find the sum of digit of a number.
# number=137
# i=0
# sum=0
# while i<number:
#     digit=number%10
#     sum+=digit
#     number=number//10
# print(sum)     


# multiplication of a 
number=137
i=0
sum=0
while i<number:
    digit=number%10
    sum*=digit
    number=number//10
print(sum)    



# reverse of a digit
number=2345
i=0
rev=0
while i<number:
    digit=number%10
    rev=rev*10+digit
    number=number//10
print(rev) 


# check if a given number is palindrome or not.
# number=int(input("enter a number"))
# i=0
# rev=0
# org=number
# while i<number:
#     digit=number%10
#     rev=rev*10+digit
#     number=number//10
# if rev==org:
#     print("it is palindrome")
# else:
#     print("it is not palindrome")



# count a digit in number using for loop
number=234
count=0
for i in str(number):
    count+=1
print(count)  

# sum of digit in number using for loop
number=258
i=0
sum=0
for i in str(number):
    digit=number%10
    sum+=digit
    number=number//10
print(sum)  



#find the multiplication of a number using for loop
number=123
i=0
mul=1
for i in str(number):
    mul=mul*int(i)
print(mul)



# sum of a digit
number=123
i=0
sum=0
for i in str(number):
    sum=sum*int(i)
    print(sum)  






   








