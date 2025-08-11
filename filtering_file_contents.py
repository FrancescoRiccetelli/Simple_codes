def filter_solutions():
    with open("correct.csv","w") as file_canc:
        pass
    with open("incorrect.csv","w") as file_canc:
        pass
    with open("solutions.csv") as file:
        for line in file:
            line = line.replace("\n", "")
            parts = line.split(";")
            name = parts[0]
            result = int(parts[2])
            operation = parts[1]
            if "-" in operation:
                operation_sot = operation.split("-")
                res = int(operation_sot[0]) - int(operation_sot[1])
                if res == result:
                    row = f"{name};{operation};{result}\n"
                    with open("correct.csv", "a") as file_correct:
                        file_correct.write(row)
                else:
                    row = f"{name};{operation};{result}\n"
                    with open("incorrect.csv", "a") as file_incorrect:
                        file_incorrect.write(row)
            elif "+" in operation:
                operation_add = operation.split("+")
                res = int(operation_add[0]) + int(operation_add[1])
                if res == result:
                    row = f"{name};{operation};{result}\n"
                    with open("correct.csv", "a") as file_correct:
                        file_correct.write(row)
                else:
                    row = f"{name};{operation};{result}\n"
                    with open("incorrect.csv", "a") as file_incorrect:
                        file_incorrect.write(row)
                