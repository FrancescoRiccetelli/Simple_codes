def find_words(search_term: str):
    lista = []
    found = []
    with open("words.txt") as file:
        for line in file:
            line = line.strip()
            lista.append(line)
        if "." not in search_term and "*" not in search_term:
            for word in lista:
                if word == search_term:
                    found.append(word)
        elif "*" in search_term:
            part = search_term.split("*")
            if part[0] == "":
                for word in lista:
                    if word.endswith(part[1]):
                        found.append(word)
            elif part[-1] == "":
                for word in lista:
                    if word.startswith(part[0]):
                        found.append(word)
        elif "." in search_term:
            for word in lista:
                match = True
                if len(search_term) == len(word):
                    for i in range(len(search_term)):
                        if search_term[i] != "." and search_term[i] != word[i]:
                            match = False
                            break
                    if match:
                        found.append(word)
    return found
