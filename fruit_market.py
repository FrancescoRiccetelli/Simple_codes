def read_fruits():
    dictionary = {}
    with open("fruits.csv") as file:
        for line in file:
            line = line.replace("\n", "")
            parts = line.split(";")
            dictionary[parts[0]] = float(parts[1])
    return dictionary

