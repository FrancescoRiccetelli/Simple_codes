import random, string

def generate_strong_password(length: int, numbers: bool, special: bool):
    list_of_car = list(string.ascii_lowercase)
    list_of_car_and_numbers = list(string.ascii_lowercase + string.digits)
    list_of_car_and_special = list(string.ascii_lowercase + "!?=+-()#")
    list_of_all = list(string.ascii_lowercase + string.digits + "!?=+-()#")
    
    password = []
    
    # Aggiungi almeno un carattere per ciascun tipo richiesto
    if numbers:
        password.append(random.choice(string.digits))
    if special:
        password.append(random.choice("!?=+-()#"))
    
    # Se non sono richiesti numeri o caratteri speciali, usa solo lettere minuscole
    if not numbers and not special:
        password += [random.choice(list_of_car) for _ in range(length)]
    else:
        # Completa la password fino alla lunghezza richiesta
        while len(password) < length:
            if numbers and special:
                password.append(random.choice(list_of_all))  # Include tutto (caratteri, numeri, speciali)
            elif numbers:
                password.append(random.choice(list_of_car_and_numbers))  # Include lettere e numeri
            elif special:
                password.append(random.choice(list_of_car_and_special))  # Include lettere e caratteri speciali
            else:
                password.append(random.choice(list_of_car))  # Solo lettere
    
    # Mescola la password per garantire casualità
    random.shuffle(password)
    
    # Converte la lista in una stringa
    password_string = "".join(password)
    
    return password_string