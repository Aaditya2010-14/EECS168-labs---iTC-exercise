'''#Excercise 1: Guess a Number Game
import random
from operator import truediv

print("Welcome to the number guessing game")
num = random.randint(1,100)
guesscounter = 0
closeg = 0
foundnum = False
playg = "y"
while playg == "y" :
    while not foundnum:
        guesscounter += 1
        guess = int(input("Please enter a number: "))
        if guess == num:
            print("you win!")
            foundnum = True
            break
        elif guess > num:
            print("sorry, your guess is too high")
        else:
            print("sorry, your guess is too low")
        a = abs(num - guess)
        b = abs(num - closeg)
        if a < b:
            closeg = guess
    print(f"you guessed the number after {guesscounter} guess(es)")
    print(f"your closest guess is {closeg}")
    playg = input("would you like to play again? (y/n)")
    foundnum = False
    guesscounter = 0
    closeg = 0
    num = random.randint(1, 100)
'''






'''#Excercise 2: ASCII
choice = 0
while not choice == 3:
    print("1) Select a specific ASCII character provided an int")
    print("2) Display visible ASCII values (33 to 126)")
    print("3) Exit")
    choice = int(input("choice: "))
    if choice == 1:
        num = int(input("Please enter a number: "))
        print(chr(num))
    elif choice == 2:
        for num in range(33,127):
            print(chr(num))
'''





'''#Excercise: 3
choice = 0
odc = 0
evc = 0
while not choice == 5:
    print("1) Summation")
    print("2) Product")
    print("3) Odd Count")
    print("4) Even Count")
    print("5) Exit")
    choice = int(input("choice: "))
    lb = int(input("lower bound: "))
    ub = int(input("upper bound: "))
    if choice == 1:
        sum = 0
        for i in range(lb,ub+1):
            sum = sum + i
        print("summation: ",sum)
    elif choice == 2:
        psum = 1 
        for i in range(lb,ub+1):
            psum = psum * i
        print("product: ",psum)
    elif choice == 3:

       for num in range(lb, ub+1):
           if not num%2 == 0 :
               odc += 1
       print("odd count ",odc)

    elif choice == 4:
        for num in range(lb, ub + 1):
            if num % 2 == 0:
                evc += 1
        print("even count ", evc)
    elif choice == 5:
        print("Goodbye!")
'''

'''#Excercise 4: Fibonacci
iterations = int(input("enter the number of iterations: "))
a = 0
b = 1
print(a)
print(b)
for i in range(2,iterations):
    c = a + b
    print(c)
    a = b
    b = c
'''

'''
Useful List Methods
Method	Description	
my_list.append(item)	Adds item to the end of list
my_list.pop(index)
my_list.pop()	Removes item at the index. If index isn't provided, it removes the last element of the list
my_list.insert(index, item)	Inserts item at the index
my_list.index(target_value)	Returns the index of the target value.
WARNING: This will cause an error that ends your program if it is not in the list
'''
