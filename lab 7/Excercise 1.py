def main():
    filem = open("test.txt","r")
    for line in filem:
        print(line, end="")
    filem.close()