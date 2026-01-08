# Display square button 5 x 5.
for i in range(5):
    for j in range(5):
        print(f"{i}" , end="\t")
    print()   


# display pattern
for i in range (8):
    for j in range(4):
        print("x",end="\t")
    print()    





# all in one pattern

    #triangle or flag one part  (ascending order)

for i in range(6):
    for j in range(i):
        print("x",end="\t")
    print() 


# # display triange in iverted form (descending)
for i in range(6,0,-1):
    for j in range(i):
        print("x",end="\t")
    print()     





#Display equilateral triangle 
# (single loop) (practice this in Nested loop)
n=6
for i in range(n):
    print(" "*(n-i),i*"x ")


# 

for i in range(1,5):
    for j in range(i):
        print(j,end="\t")
    print() 
for i in range(1,5):
    for j in range(i):
        print(j,end="\t")
    print()  


# inverted triangle pattern

for i in range(6,0,-1):
    for j in range(i):
        print(j,end="\t")
    print()   


# flag and inverted flag
for i in range(5):
    for j in range(i):
        print(i,end="\t")
    print()        
for i in range(5,0,-1):
    for j in range(i):
        print(i,end="\t")
    print() 







