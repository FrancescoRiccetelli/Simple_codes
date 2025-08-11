import string

def separate_characters(my_string: str):
    letters = "".join(filter(lambda c: c in string.ascii_letters, my_string))
    simbols = "".join(filter(lambda c: c in string.punctuation, my_string))
    anything_else = "".join([c for c in my_string if c not in string.ascii_letters])
    anything_else2 = "".join([c for c in anything_else if c not in string.punctuation])                     
    car = (letters, simbols, anything_else2)
    return car
