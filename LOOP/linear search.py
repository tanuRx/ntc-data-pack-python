#  linear search algorithm



# find  the largest
# numbers=[13, 17, 24, 3, 68, 97, 121, 45, 67, 7]
# largest=numbers[0]
# for i in numbers:
#     if i>largest:
#         largest=i
# print(largest)        




# Given a list of numbers [12,15,56,5,4,97,1,17,19], write a program to find the smallest numbr using a for loop

numbers=[12 , 15 , 56 , 5 , 4 , 97 , 1 , 17 , 19]
smallest=numbers[0]
for i in numbers:
    if i<smallest:
        smallest=i
print(smallest)   