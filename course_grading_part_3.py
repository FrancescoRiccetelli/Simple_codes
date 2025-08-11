
student_info = input("Student information: ")
exercise_data = input("Exercises completed: ")
exam_points = input("Exam points: ")

exe = {}
student = {}
exam = {}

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

with open(exam_points) as file3:
    for line in file3:
        line = line.replace("\n" , "")
        parts = line.split(";")
        if parts[0] == "id":
            continue
        id = parts[0]
        tot = 0
        for points in parts[1:]:
            tot += int(points)
        exam[id] = tot

wn = "name"
wen = "exec_nbr"
wecp = "exec_pts."
weep = "exm_pts."
wt = "tot_pts."
wg = "grade"

print(f"{wn:30}{wen:10}{wecp:10}{weep:10}{wt:10}{wg:10}")

for id, name in student.items():
    tot_points = 0
    grade = 0
    name_surname = name[0] + " " + name[1]
    if id in exe:
        grade_from_exe = (exe[id]*100) // 400
        tot_points += grade_from_exe
        if id in exam:
            tot_points += exam[id]
        else:
            print("Esame non svolto")
    else:
        print("Esercizi non svolti")
    if 0 <= tot_points <= 14:
        grade = 0
    elif 15 <= tot_points <= 17:
        grade = 1
    elif 18 <= tot_points <= 20:
        grade = 2
    elif 21 <= tot_points <= 23:
        grade = 3
    elif 24 <= tot_points <= 27:
        grade = 4
    elif tot_points >= 28:
        grade = 5
    print(f"{name_surname:30}{exe[id]:<10}{grade_from_exe:<10}{exam[id]:<10}{tot_points:<10}{grade:<10}")
