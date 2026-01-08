
# write a python program to countdown from 10 to 0
# i=10
# while i>=0:
#     print(i)
#     i=i-1     





# for i in range(1,51):
#     if i%2==0:
#         print(i,end="\t")
#         if i%10==0:
#             print()



# for i in range(1,7):
#     if i%2==0:
#         print(i,end="\t") 
# print()
# for i in range(7,13):
#     if i%2==0:
#         print(i,end="\t") 
# print()
# for i in range(13,19):
#     if i%2==0:
#         print(i,end="\t")
# print()
# for i in range(19,25):
#     if i%2==0:
#         print(i,end="\t")



#CONTINUE
# for i in range(1,11):
#     if i==5 or i==6:
#         continue
#     print(i) 



#to take input of five sujects in a loop
# for i in range(1,6):
#     sub=int(input("enter the marks of sub {i}:"))   
#     total=total+sub
#     average=total/3
#     print(total)
#     print(average)




# 
# given_string="one piece"
# for i in given_string:
#     if i == "i":
#         continue
#     print(i)







# display each fruits name
# fruits=["apple","banana","apple","cherry","dragon fruit","apple","kiwi","apple","orange"]
# i=0
# count=0
# while i<len(fruits):
#     print(fruits[i])
#     count=count+1
#     print(count)
#     i=i+1



# # count apple in fruit using while loop
# fruit=["Apple","banana","Apple","cherry","dragon fruit","Apple","kiwi","Apple","orange"]
# i=0
# count=0
# while i<len(fruit):
#     if fruit[i]=="Apple":

#         count=count+1
#     i=i+1
# print(count)  




# write a python program to search a fruit . if found display "fruit is found",else "not found"
# to  display each fruits
# fruits=["apple","banana","mango","dragon fruit"]
# search_fruit=input("enter a search fruit:")
# for i in fruits:
#     print(i)











# FOR ELSE , WHILE ELSE :

# a)  search fruits FOR ELSE:   
# fruits=["apple","banana","mango","dragon fruit"]
# searchfruit=input("enter a search fruit:")
# for i in fruits:
#     if searchfruit==i:
#         print("fruit is found.")
#         break
# else:
#         print("fruit is not found.")    



# b) using while loop WHILE ELSE:

fruits=["apple","banana","mango","dragon fruit"]
searchfruit=input("enter a search fruit:")
i=0
while i<len(fruits):
    if searchfruit==fruits[i]:
        print("fruit is found.")
        break
    i=i+1
else:
    print("fruit is not found.")    



#write a python program to  





