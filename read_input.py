def read_input(ask, n1, n2):
    while True:
        try:
            number = int(input(ask))
            if number > n1 and number < n2:
                return number
        except ValueError:
            pass
        print(f"You must type in an integer between {n1} and {n2}")
