student_info = input("Student information: ")
exercise_data = input("Exercises completed: ")

exe = {}
student = {}

with open(exercise_data) as file:
    for line in file:
        line = line.replace("\n", "")
        parts = line.split(";")
        if parts[0] == "id":
            continue
        id = parts[0]
        tot = 0
        for item in parts[1:]:
            tot += int(item)
        exe[id] = tot

with open(student_info) as file2:
    for line in file2:
        line = line.replace("\n" , "")
        parts = line.split(";")
        if parts[0] == "id":
            continue
        id = parts[0]
        student[id] = []
        for name in parts[1:]:
            student[id].append(name)


for id, name in student.items():
    if id in exe:
        tot = exe[id]
        print(f"{name[0]} {name[1]} {tot}")