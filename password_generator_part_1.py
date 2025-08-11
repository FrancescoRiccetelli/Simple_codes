import random , string

def generate_password(lenght : int):
    list_of_car = list(string.ascii_lowercase)
    password = random.sample(list_of_car, lenght)
    password_string = "".join(password)
    return password_string
