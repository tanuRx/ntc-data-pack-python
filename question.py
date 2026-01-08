#  IN a LBEF canteen ,if total bill is between rs.5000-10000 then 5% discount is applied.if the bill is between rs 10000-15000 then 10% dis is applied 
# if the total bill amount exceeds rs 15000 then 15% dis is applied. write a python program to calculate the final bil l amount customer has to pay.


bill=int(input("enter your food bill"))
if bill>=5000 and bill<=10000:
    finalbill=int(bill-(5/100)*bill)
    print(finalbill)
elif bill>=10000 and bill<=15000:
    finalbill=int(bill-(10/100)*bill)
    print(finalbill)
else:
    finalbill=int(bill-(15/100)*bill)
    print(finalbill)   



