import numbers


def acceptnumbers(namefile):
    numvalue = []
    filem = open(namefile+".txt", "r")
    counter = 0
    currentline = []
    l1 = ""
    for line in filem:
        l1 = line
        currentline = l1.split(" ")
        numvalue.append((currentline))
        counter += 1
    filem.close()
    return numvalue

def avg(numvalues):
    sumline = 0.0
    totalsum = 0.0
    avgwrite = open("average.txt", "w")
    for i in range(4):
        for j in range(4):
            totalsum += float(numvalues[i][j])
    totalsum = totalsum / 16.0
    avgwrite.write(f"Total average: {totalsum}\n")

    for i in range(4):
        for j in range(4):
            sumline += float(numvalues[i][j])
            avgvalues = sumline/4.0
        avgwrite.write(f"Row {i+1} average: {avgvalues}\n")
        sumline = 0.0


    avgwrite.close()

def reversed(numvalues):
    revwrite = open("reversed.txt", "w")
    makeline = ""
    for i in range(4):
        for j in range(4):
            makeline = str(float(numvalues[i][j]))+ " " + makeline
        revwrite.write(f"{makeline}\n")
        makeline = ""
    revwrite.close()

def flipped(numvalues):
    flipwrite = open("flipped.txt", "w")
    makeline = ""
    for i in range(3,-1,-1):
        for j in range(4):
            makeline +=  " " + str(float(numvalues[i][j]))
        flipwrite.write(f"{makeline}\n")
        makeline = ""
    flipwrite.close()

def main():

    namefile = input("Enter file name: ")
    numvalue = acceptnumbers(namefile)
    avg(numvalue)
    reversed(numvalue)
    flipped(numvalue)

main()