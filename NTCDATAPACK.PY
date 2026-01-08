print("NTC Main Menu")
while True:
    print("1)All time data pack")
    print("2)Recurring pack")
    print("3)SMS pack")
    print("4)Unlimited Facebook/Youtube Pack")
    print("5) Exit")
    choice=int(input("select an offer according to ur desire:"))
    if choice == 1:
        while True:
            print("All time data pack")
            print("1) 1GB @ Rs 30 - 1 Day")
            print("2)4GB @Rs 99 -1 Day")
            print("3)5 GB @ Rs 109 - 7 Days")
            print("4)12 GB @ Rs 199 - 7 Days")
            subchoice=int(input("select any pack "))
            if subchoice==1:
                print("1GB for rs 30 is selected")
                break
            elif subchoice==2:    
                print("4GB pack for rs 99  is selected")
                break
            elif subchoice==3:
                print("5GB pack for rs 109 is selected")
                break
            elif subchoice==4:
                print("12GB pack  for rs 199 is selected")
                break
            elif subchoice==5:
                break
            else:
                print("Invalid choice")
    if choice==2:
        while True:
            print("1.	700MB / Day @ Rs 299 - 28 Days")
            print(" 2.	1.5GB / Day @ Rs 599 - 28 Days")
            print("3.	Back to Main Menu")
            subchoice==int(input("select any pack"))
            if subchoice==1:
                print("700MB pack is selected")
                break
            elif subchoice==2:
                print("1.5GB pack is selected") 
                break 
            elif subchoice==3:
                break
            else:
                print("Invalid choice")
    if choice==3:
        while True:
            print("1.	200 SMS @ Rs 35 -1 Day")
            print("2.200 SMS @ Rs 60 - 7 Days")
            print("3.500 SMS @ Rs 150 - 28 Days")
            print("4.Back to Main Menu")
            subchoice=int(input("select an offer"))
            if subchoice==1 :
                print("200 SMS pack for 1 days is selected")
            elif subchoice==2:
                print("200 SMS pack for 7 days is selected")
            elif subchoice==3:
                print("500 SMS pack for 28 days is selected")
            elif subchoice==4:
                break    
            else:
                print("Invalid choice")
    if choice==4:
        while True:
            print("1.	Unlimited Facebook @ Rs 55 - 3 Days")
            print("2.Unlimited YouTube @ Rs 55 - 3 Days")
            print("3.Back to Main Menu")
            subchoice=int(input("select an offer"))
            if subchoice==1:
                print("Unlimited Facebook offer for 3 days is selected")
            elif subchoice==2:
                print("Unlimited Youtube offer for 3 days is selected")
            elif subchoice==3:
                break    
            else:
                print("Invalid choice")

                



