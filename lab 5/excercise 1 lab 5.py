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
        ITR = int(input("Enter index: "))
        ITR = ITR - 1
        word = shoplist[ITR]
        noe = len(word)
        fs = word[0]
        ls = word[noe-1]
        word =""
        for i in range(1,noe):
            word= word + "-"
        word = fs + word + ls
        shoplist[ITR]=word
    if choice == 3:
        for index, item in enumerate(shoplist, start=1):
            print(index, ") ", item)
    if choice == 4:
        print("Goodbye!")