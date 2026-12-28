choice = 0
shoplist = []
while choice != 4:

    print("Welcome to your shopping list")
    print("1) Add item")
    print("2) Check off item")
    print("3) Print list")
    print("4) Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        ITA = input("Enter item: ")
        shoplist.append(ITA)
    if choice == 2:
        ITR = input("Enter item: ")
        RI = int(shoplist.index(ITR))
        shoplist.pop(RI)
    if choice == 3:
        for index, item in enumerate(shoplist, start=1):
            print(index, ") ", item)
    if choice == 4:
        print("Goodbye!")