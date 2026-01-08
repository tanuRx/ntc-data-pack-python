# ARMSTRONG NUMBER
number=9474
temp=number
i=0
count=0
while i<temp:
    count+=1
    temp=temp//10  
     
temp=number
i=0
arm=0
while i<temp:
    digit=temp%10
    arm=arm+digit**count
    temp=temp//10
print(arm)
if number==arm:
    print("Narcissit number")
else:
    print("Not narcissit number")        
