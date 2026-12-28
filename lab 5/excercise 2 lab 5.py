overmis = "n"
planets = []
while not overmis == "y":
    NewP = input("Enter a planet name: ")
    planets.append(NewP.lower())
    overmis = input("Is the misson over? (y/n): ")
neighp = input("Which Planet do you want the neighbours for?: ")
indexp = planets.index(neighp.lower())
try:
    print(" "*5,planets[indexp-1])
    print(" "*5,planets[indexp+1])
except IndexError:
    print("")
print("Program ending..")

