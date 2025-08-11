import re
def change_case(orig_string: str):
    new_string = ""
    for car in orig_string:
        if car.isupper():
            new_string += car.lower()
        elif car.islower():
            new_string += car.upper()
        else:
            new_string += car
    orig_string = new_string
    return orig_string

def split_in_half(orig_string: str):
    middle = len(orig_string) // 2
    tuple_string = (orig_string[:middle], orig_string[middle:])
    return tuple_string

def remove_special_characters(orig_string: str):
    new_string = re.sub(r"[^\w\s]|_", "", orig_string)
    orig_string = new_string
    return orig_string
