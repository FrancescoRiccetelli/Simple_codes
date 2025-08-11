def matrix_sum():
    tot = 0
    with open("matrix.txt") as file:
        for line in file:
            line = line.replace("\n" , "")
            elements = line.split(",")
            for item in elements:
                tot += int(item)
    return tot


def matrix_max():
    with open("matrix.txt") as file:
        list = []
        for line in file:
            line = line.replace("\n" , "")
            line = line.split(",")
            for item in line:
                list.append(int(item))
    big = max(list)
    return big

def row_sums():
    row_tot = []
    with open("matrix.txt") as file:
        for line in file:
            tot = 0
            line = line.replace("\n" , "")
            line = line.split(",")
            for item in line:
                tot += int(item)
            row_tot.append(tot)
    return(row_tot)

