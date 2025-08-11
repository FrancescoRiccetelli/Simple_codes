while True:
    print("1 - add an entry, 2 - read entries, 0 - quit")
    decision = int(input("Function: "))
    if decision == 0:
        print("Bye now!")
        break
    elif decision == 1:
        entry = input("Diary entry: ")
        with open("diary.txt", "a") as file:
            file.write(f"{entry}\n")
        print("Diary saved")
    elif decision == 2:
        with open("diary.txt") as file:
            print("Entries:")
            for line in file:
                print(line.strip())