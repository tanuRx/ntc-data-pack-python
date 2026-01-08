year=int(input("enter a year"))
print("leap year" if (year%4==0 and year%100!=0) or year%400==0  else "not a leap year")