row = int(input("enter the dimensions of the board: "))
col = row
grid = []
rows = []
for i in range(row):
    rows.append(i)
for i in range(col):
    grid.append(rows)
rowR = int(input("enter row for rook: "))
colR = int(input("enter column for rook: "))

for i in range(col):
    for j in range(row):
        if i == rowR and j == colR:
            print("R",end="")
        elif j == colR:
            print("|",end="")
        elif i == rowR:
            print("-",end="")
        else:
            print("*",end="")
    print("")

#--------------------------------------------------part 2------------------------------------------------
print("enter dimensions of the pawn")
rowP = int(input("enter row for pawn: "))
colP = int(input("enter column for pawn: "))

pawnprint = False
for i in range(col):
    for j in range(row):
        if i == rowP and j == colP:
            pawnprint = True
            if rowR == rowP or colR == colP:
                print("X",end="")
            else:
                print("P",end="")
        if i == rowR and j == colR:
            print("R",end="")
        elif j == colR and not pawnprint:
            print("|",end="")
        elif i == rowR and not pawnprint:
            print("-",end="")
        else:
            if not pawnprint:
                print("*", end="")
        pawnprint = False
    print("")
