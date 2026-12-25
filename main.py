# Expense Tracker Project

expenseList = [] #list of expenses in form of dictionary
print(" Welcome to Expense Tracker : Karcha kam kiya karo ")

while True:
    print("====== MENU ======")
    print("1. Add Expenses")
    print("2. View All Expenses")
    print("3. View Total Kharcha")
    print("4. Exit")

    choice = int(input("Please Enter Your Choice: "))

#1. Add Expense
    if(choice == 1):
        date = input("kis date par kharcha kiya tha?: ")
        category = input("kis type ka khrcha kiya? (food,travel,makeup,books): ")
        description = input("aur detail dedo: ")
        amount = float(input("kitne ka khrcha tha?: "))

        expense = {
            "date" : date,
            "category" : category,
            "description" : description,
            "amount" : amount
        }

        expenseList.append(expense)
        print("\n DONE bro. Expenses is added succesfully")

#2. View All Expenses
    elif(choice == 2):
         if(len(expenseList) == 0 ):
            print("No Expenses Added. Jao pehle khrcha karo. ")
         else:
            print("====== Ye y apka sara expenses ======")
            count = 1
            for eachKharcha in expenseList:
                print(f"Kharcha Number {count} -> {eachKharcha["date"]}, {eachKharcha["category"]}, {eachKharcha["description"]}, {eachKharcha["amount"]}")
                count = count+1

#3. View total Spending
    elif(choice == 3):
        total = 0
        for eachKharcha in expenseList:
            total = total + eachKharcha["amount"]

        print("\n TOTAL KHARCHA = ", total)

#4. EXIT
    elif(choice == 4):
        print("Dhanyawad aapne humara system use kiya")
        break
        
    else:
        print("INVALID CHOICE. TRY AGAIN:")