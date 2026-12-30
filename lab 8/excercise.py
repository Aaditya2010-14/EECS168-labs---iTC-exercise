



def build_count(words):
    repeated = {}
    wordcount = len(words)
    for k in range(wordcount):
        check = words[k] in repeated
        if check:
            repeated[words[k]] = repeated[words[k]] + 1
        else:
            repeated[words[k]] = 1
    return repeated

def clean_word(word):
    amtofc = len(word)
    neword = ""
    for i in range (amtofc):
        if word[i].isalpha():
            neword = neword + word[i]
    return neword
def unique_words(words):
    values= words.values()
    keys= words.keys()
    values = list(values)

    keys = list(keys)
    unique = []
    for i in range (len(values)):
        if values[i] == 1:
            unique.append(keys[i])
    return unique

def repeated_words_names(words):
    values = words.values()
    keys = words.keys()
    values = list(values)

    keys = list(keys)
    unique = []
    for i in range(len(values)):
        if not values[i] == 1:
            unique.append(keys[i])
    return unique

def repeated_words_numbers(words):
    values = words.values()
    keys = words.keys()
    values = list(values)

    keys = list(keys)
    unique = []
    for i in range(len(values)):
        if not values[i] == 1:
            unique.append(values[i])
    return unique

def main():
    print("Welcome to the word counter".center(20, '='))
    filename = input("Enter a file name: ")
    print(f"The file {filename} has been processed.")
    print("Output stored in word_count.txt and unique_words.txt")
    print("Exiting...")
    rj = open(filename,"r")
    counter = 0
    wordcount = 0
    alllines = []
    allwords = []
    eachline = []
    for line in rj:
        counter = counter + 1
        alllines.append(line)
    for i in range(counter):
        eachline = []
        eachline = alllines[i].split()
        wordinline = len(eachline)
        for i in range(wordinline):
            allwords.append(eachline[i])
            wordcount = wordcount + 1
#removing quotes cleaning word
    for k in range(wordcount):
        cword = allwords[k]
        if cword[0] == "'" and cword[len(cword)-1] == "'":
          cword = cword[1:len(cword)-1]
        cword = clean_word(cword)
        allwords[k] = cword

    alwords = build_count(allwords)
    unique = unique_words(alwords)
    repwords = repeated_words_names(alwords)
    repnumbers = repeated_words_numbers(alwords)

    numofunique = len(unique)
    uni = open("unique_words.txt","w")
    uni.write(f"Here is a list of words that appear exactly one time in {filename}:\n")
    for i in range (numofunique):
        uni.write(str(unique[i])+"\n")
    uni.close()

    wordc = open("word_count.txt","w")
    for i in range(len(repwords)):
        wordc.write(str(f"{repwords[i]} : {repnumbers[i]}")+"\n")
    wordc.close()

main()