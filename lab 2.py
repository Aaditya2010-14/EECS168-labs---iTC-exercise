'''Excercise 3 :Soda Packer

sodas = int(input("enter number of sodas you have "))
fridges = int(sodas / 24)
sodas = sodas % 24
sixp = int(sodas/6)
sodas = sodas % 6
remsod = sodas

print("fridges:", fridges)
print("six-packs :", sixp)
print("singles:", remsod)'''





'''Excersice 2: Long Division printer

numer = int(input("enter numerator "))
denom = int(input("enter denominator "))
quo = int(numer / denom)
resto = numer % denom

print(f"{numer} / {denom} = {quo} Remainder {resto}")'''






'''#Exercise 4: Restaurant

print("="*30)
print("WELCOME TO THE RESTAURANT")
print("="*30)

numcoldp = 0.00
amtcoldp = 0.00
numgrillc = 0.00
amtgrillc = 0.00
numpie = 0.00
amtnumpie = 0.00

coldp = input("Do you want cold pasta? (y/n) ")
if coldp == "y":
    numcoldp = float(input("how many"))
    if numcoldp < 0:
        numcoldp = 0
    amtcoldp =  numcoldp * 2.50

grillc = input("Do you want grill cheese? (y/n) ")
if grillc == "y":
    numgrillc = float(input("how many"))
    if numgrillc < 0:
        numgrillc = 0
    amtgrillc = numgrillc * 5.50

pie = input("Do you want pie? (y/n) ")
if pie == "y":
    numpie = float(input("how many"))
    if numpie < 0:
        numpie = 0
amtnumpie = numpie * 3.00

age = int(input("How old are you?"))
if age < 5:
    amtnumpie = 0
print(f"{numcoldp} Cold Pasta @ 2.50 ==> {amtcoldp}")
print(f"{numgrillc} Grill Cheese @ 5.50 ==> {amtgrillc}")
print(f"{numpie} Pie @ 3.00 ==> {amtnumpie}")

subtotal = amtcoldp + amtgrillc + amtnumpie
tax = subtotal * 0.08
print(f"Subtotal: {subtotal}")
print("Tax: ", tax)
subtotal = tax + subtotal
discount = 0.00
if age >= 55:
    discount = subtotal * 0.55
    subtotal = subtotal * 0.45
print(f"Discount: {discount}")
print("="*30)
print(f"Total: {subtotal}")
print("Please come again!")'''


