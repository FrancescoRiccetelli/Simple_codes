
student_info = input("Student information: ")
exercise_data = input("Exercises completed: ")
exam_points = input("Exam points: ")
course_info = input("Course information: ")

exe = {}
student = {}
exam = {}
c_info = {}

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

with open(course_info) as file4:
    values = []
    for line in file4:
        line = line.strip()
        parts = line.split(":")
        value = parts[1].strip()
        values.append(value)
    c_name = values[0]
    c_points = values[1]
    c_info[c_name] = c_points



with open("results.txt", "w") as res_file:
    wn = "name"
    wen = "exec_nbr"
    wecp = "exec_pts."
    weep = "exm_pts."
    wt = "tot_pts."
    wg = "grade"
    title = f"{c_name}, {c_info[c_name]} credits"
    undertitle = "=" * len(title)
    res_file.write(title +"\n")
    res_file.write(undertitle + "\n")
    res_file.write(f"{wn:30}{wen:10}{wecp:10}{weep:10}{wt:10}{wg:10}" +"\n")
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
        res_file.write(f"{name_surname:30}{exe[id]:<10}{grade_from_exe:<10}{exam[id]:<10}{tot_points:<10}{grade:<10}" + "\n")

with open("results.csv", "w") as csv_result:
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
        csv_result.write(f"{id};{name_surname};{grade}" + "\n")
