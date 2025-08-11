import difflib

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
sugg_row = ""
i = 0
j = 0
for word in sentence:
    if word.lower() not in words:
        wrong_words.append(word)
        row += "*" + wrong_words[j] +"*" + " "
        j+=1
        close = difflib.get_close_matches(word, words)
        sugg_row += f"{word}: "
        for suggestion in close:
            sugg_row += f"{suggestion}"
            if suggestion != close[-1]:
                sugg_row += ", "
            else:
                sugg_row += "\n"
    else:
        row += word + " "
    i+=1

print(row)
print("suggestions:")
print(sugg_row)