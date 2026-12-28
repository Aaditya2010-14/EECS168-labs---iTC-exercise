decide = 0
while not decide == 6:
    print("1) Checkerboard")
    print("2) Twin Islands (only even row and columns)")
    print("3) Running Total")
    print("4) Upper Left Triangle")
    print("5) Upper Right Triangle")
    print("6) Exit")
    choice = int(input("Enter your choice: "))

    if not choice == 5 and not choice == 4 and not choice == 6:
        row = int(input("Enter your row: "))
        col = int(input("Enter your column: "))

    if choice == 1:
        row = row + 1
        worde = ""
        wordo = ""
        for i in range(0, col):
            if i % 2 == 0:
                worde = worde + "O"
                wordo = wordo + "X"
            else:
                worde = worde + "X"
                wordo = wordo + "O"
        for i in range(1, row):
            if i % 2 == 0:
                print(wordo)
            else:
                print(worde)

    if choice == 2:
        for i in range(1, row + 1):
            if i <= row // 2:
                for j in range(0, col // 2):
                    print("!", end="")
                for k in range(col // 2, col):
                    if k == col - i:
                        print("*", end="")
                    else:
                        print("~", end="")
                print("")
            if i > row // 2:
                for j in range(0, col // 2):
                    if j == col - i:
                        print("*", end="")
                    else:
                        print("~", end="")
                for k in range(col // 2, col):
                    print("?", end="")
                print("")

    if choice == 3:
        counter = 1
        for i in range(1, row + 1):
            for j in range(1, col + 1):
                if not j == col:
                    print(f"{counter},", end="")
                else:
                    print(counter)
                counter += 1

    if choice == 4:
        col = int(input("Enter your column: "))
        for i in range(0, col + 1):
            for j in range(0, col + 1 - i):
                print("*", end="")
            print("")

    if choice == 5:
        col = int(input("Enter your column: "))
        for i in range(0, col):
            for k in range(0, i):
                print(" ", end="")
            for j in range(0, col - i):
                print("*", end="")
            print("")

    decide = choice
