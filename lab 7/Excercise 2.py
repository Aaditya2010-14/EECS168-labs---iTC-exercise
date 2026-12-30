def print_menu():
    menu = " 1) Count digits \n 2) Sum digits \n 3) Is Palindrome \n 4) Reverse \n 5) Exit"
    print(menu)

def last_digit(num):
    return int(num%10)

def remove_last_digit(num):
     return int(num / 10)

def add_digit(num, new):
    return int(int(num*10) + int(new))

def reverse(num):
    newnum = 0
    while not num == 0:
        a  = last_digit(num)
        num = remove_last_digit(num)
        newnum = int((newnum*10)+a)
    return newnum

def is_palindrome(num):
    chknum = reverse(num)
    if num == chknum:
        return True
    else:
        return False

def count_digits(num):
    counter = 0
    while not num == 0:
        num = remove_last_digit(num)
        counter+=1
    return counter

def sum_digits(num):
    newnum = 0
    while not num == 0:
        a = last_digit(num)
        num = remove_last_digit(num)
        newnum = int(newnum + a)
    return newnum

def main():
    choice  = 0
    while not choice == 5:
        print_menu()
        choice = int(input("Enter your choice: "))
        if not choice == 5:
            num = int(input("enter a positive integer: "))

        if choice == 1:
            print(f"number of digits in number: {count_digits(num)}")
        elif choice == 2:
            print(f"sum of digits in number: {sum_digits(num)}")
        elif choice == 3:
            print(is_palindrome(num))
        elif choice == 4:
            print(f"reverse number: {reverse(num)}")
        elif choice == 5:
            print("goodbye!")

main()