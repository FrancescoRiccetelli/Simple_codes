def search_by_name(filename: str, word: str):
    with open(filename) as file:
        search = []
        title_list = []
        lines = file.readlines()
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if line:  # Se la linea non è vuota
                try:
                    time = int(line)  # Prova a ottenere il tempo dalla riga
                    if time > 0:
                        title_list.append(lines[i-1].strip())
                except ValueError:
                    pass  # Ignora se la linea non è un numero
            i += 1
        for title in title_list:
            if word.lower() in title.lower():
                search.append(title) 
        return search
                
def search_by_time(filename: str, prep_time: int):
    with open(filename) as file2:
        search_time = []
        lines = file2.readlines()
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if line:  # Se la linea non è vuota
                try:
                    time = int(line)  # Prova a ottenere il tempo dalla riga
                    if time <= prep_time:
                        recipe_name = lines[i - 1].strip()  # Ottieni il nome della ricetta
                        search_time.append(f"{recipe_name}, preparation time {time} min")
                except ValueError:
                    pass  # Ignora se la linea non è un numero
            i += 1
        return search_time

def search_by_ingredient(filename: str, ingredient: str):
    found = []
    dictionary = {}
    with open(filename) as file2:
        title_list = []
        lines = file2.readlines()
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if line:  # Se la linea non è vuota
                try:
                    time = int(line)  # Prova a ottenere il tempo dalla riga
                    if time > 0:
                        title_list.append(lines[i-1].strip())
                except ValueError:
                    pass  # Ignora se la linea non è un numero
            i += 1
    with open(filename) as file3:
        i = 0
        lines = file3.readlines()
        while i < len(lines):
            if lines[i].strip() in title_list:
                title = lines[i].strip()
                i+=1
                dictionary[title] = []
                while i< len(lines) and lines[i].strip() not in title_list:
                    dictionary[title].append(lines[i].strip())
                    i+=1
                    
        for title in dictionary:
            if ingredient in dictionary[title]:
                found.append(f"{title}, preparation time {dictionary[title][0]} min")
        return found