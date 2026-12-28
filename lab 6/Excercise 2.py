#Wheel of Python
from cmath import phase

print("lets play WHEEL OF PYTHON!")

helpL = input("Choose 5 Letters to help: ")
if not len(helpL) == 5:
     while not len(helpL) == 5:
        print("please enter 5 Letters")
        helpL = input("Choose 5 Letters to help: ")

phrase = "Python is Fun"
lphrase =["?","?","?","?","?","?"," ","?","?"," ","?","?","?"]
noc = len(helpL)
for i in range(noc):
    for j in range(len(phrase)):
        if phrase[j].lower() == helpL[i].lowr():
            lphrase[j] = helpL[i]
            break
for i in range(len(lphrase)):
    print(lphrase[i],end="")
print("")
guess = input("enter your guess: ")
if guess == phrase:
    print("You Win!")



