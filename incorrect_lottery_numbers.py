def filter_incorrect():
    with open("lottery_numbers.csv") as file:
        lista_da_analizzare = []
        analized = []
        filtered_analized = []
        for line in file:
            line = line.strip()
            parts = line.split()
            part = parts[1:]
            string_parts = " ".join(part)
            m_string = string_parts.replace(";",",")
            analizing = m_string.split(",")
            lista_da_analizzare.append(analizing)
        
        for lista in lista_da_analizzare:
            try:
                checked_n = []
                n_week = int(lista[0])
                numbers = lista[1:]
                checked_n.append(n_week)
                for number in numbers:
                    try:
                        checked_n.append(int(number))
                    except ValueError:
                        pass
                analized.append(checked_n)
            except ValueError:
                pass
        filtered = []
        for lista in analized:
            if len(lista) == 8 and all(0 <= number <= 99 for number in lista):
                filtered.append(lista)
        analized = filtered
        for lista in analized:
            num_week = lista[0]
            duplicati_da_controllare = lista[1:]  
            doppio = False  
            for i in range(len(duplicati_da_controllare)):
                check = duplicati_da_controllare[i]
                count = 0  
                for j in range(len(duplicati_da_controllare)):
                    if check == duplicati_da_controllare[j]:
                        count += 1
                if count > 1:
                    doppio = True
                    break  
            if not doppio:
                filtered_analized.append(lista)

        analized = filtered_analized
        print(analized)
    with open("correct_numbers.csv", 'w') as file2:
        for lista in analized:
            row = f"week {lista[0]};"
            for number in lista[1:]:
                if number == lista[-1]:
                    row += f"{number}"
                else:
                    row +=f"{number},"
            file2.write(f"{row}" + "\n")
