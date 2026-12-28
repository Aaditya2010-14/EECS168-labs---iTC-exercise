from traceback import print_list
def printlist(mylist):
    for item in mylist:
        print(item,end="")
    print("")
stringwrd = input("Enter a word: ")
word = list(stringwrd)
choice = 0
while not choice == 5:
    print("1) shift left")
    print("2) shift right")
    print("3) reverse")
    print("4) mirror")
    print("5) exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        fs = word[0]
        word.append(fs)
        word.pop(0)
        printlist(word)
    elif choice == 2:
        noe = len(word)
        lw = word[noe-1]
        word.insert(0,lw)
        noe = len(word)
        word.pop(noe-1)
        printlist(word)
    elif choice == 3:
       noe = len(word)
       revword = []
       for i in range(noe):
          revword.append(word[noe-1-i])
       printlist(revword)
       word = revword
    elif choice == 4:
       noe = int(len(word))
       for i in range(noe):
           word[noe-i-1] = word[i]
       printlist(word)



