while True:
    decision = int(input("1 - Add word, 2 - Search, 3 - Quit "))
    if decision == 3:
        print(f"Function: {decision}")
        print("Bye!" + "\n")
        break
    elif decision == 1:
        #print(f"Function: {decision}")
        word_f = input("The word in Finnish: ")
        word_e = input("The word in English: ")
        with open("dictionary.txt", "a") as file:
            row = f"{word_f};{word_e}" + "\n"
            file.write(row)
    elif decision == 2:
        #print(f"Function: {decision}")
        search = input("Search term: ")
        with open("dictionary.txt") as file:
            lista = []
            for line in file:
                line = line.strip()
                parts = line.split(";")
                lista.append(parts)
            for doppia in lista:
                if search in doppia[0] or search in doppia[1]:
                    print(f"{doppia[0]} - {doppia[1]}")
                
            
