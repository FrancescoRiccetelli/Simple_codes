words = []
wrong_words = []
with open("wordlist.txt") as file:
    for line in file:
        line = line.replace("\n" , " ")
        parts = line.split(" ")
        for item in parts:
            words.append(item)

sen = input("Write text: ")
sentence = sen.split(" ")
row = ""
i = 0
j = 0
for word in sentence:
    if word.lower() not in words:
        wrong_words.append(word)
        row += "*" + wrong_words[j] +"*" + " "
        j+=1
    else:
        row += word + " "
    i+=1

print(row)