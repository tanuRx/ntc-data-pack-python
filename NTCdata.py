
print("NTC MAIN MENU")
print("1)ALL Time data pack") 
print("2)Recurring pack")
print("3)Unlimited Facebook/Youtube pack")
choice=int(input("Thanks for choosing ntc .please enter your choice of ntc pack.(1-4)"))
if choice==1:
    print("All time data pack")
    print("1) 1GB @ Rs 30-1 Day")
    print("2) 4GB @ Rs 99-1 Day")
    print("3) 5GB @ Rs 109-7 Days")
    print("4) 12GB @ Rs 199-7 Days")
    subchoice=int(input("select an offer according to ur desire:"))
    if subchoice==1:
        print("1GB is selected")
    elif subchoice==2:    
        print("4GB pack is selected")
    elif subchoice==3:
        print("5GB pack is selected")
    elif subchoice==4:
        print("12GB pack is selected")
    else:
        print("Invalid choice")
elif choice==2:
    print("Reccuring Pack")
    print("1) 700MB / Day @ Rs 299")
    print("2) 1.5GB / Day @ Rs 599")
    subchoice=int(input("select your required offer"))
    if subchoice==1:
        print("700MB pack is selected")
    elif subchoice==2:
        print("1.5GB pack is selected")  
    else:
        print("Invalid choice")
elif choice==3:
    print("SMS PACK")
    print("1) 200MB @ Rs 35 - 1 Day")  
    print("2) 200MB @ Rs 60 - 7 Days")
    print("3) 500MB @ Rs 150 - 28 Days")
    subchoice=int(input("select an offer"))
    if subchoice==1 :
        print("200MB pack for 1 days is selected")
    elif subchoice==2:
        print("200MB pack for 7 days is selected")
    elif subchoice==3:
        print("500MB pack for 28 days is selected")
    else:
        print("Invalid choice")
elif choice==4:
    print("Unlimited Facebook/Youtube Pack")
    print("1) Unlimited Facebook @ Rs 55-3 Days")
    print("2) Unlimited Youtube @ Rs 55-3 Days")
    subchoice=int(input("select an offer"))
    if subchoice==1:
        print("Unlimited Facebook offer for 3 days is selected")
    elif subchoice==2:
        print("Unlimited Youtube offer for 3 days is selected")
    else:
        print("Invalid choice")



