import csv
from datetime import datetime,timedelta
def final_points():
    final_dictionary = {}
    exercise_dictionary = {}
    start_time_dic = {}
    with open("start_times.csv") as file:
        for line in csv.reader(file, delimiter = ";"):
            name = line[0]
            time = datetime.strptime(line[1], "%H:%M")
            start_time_dic[name] = time
    with open("submissions.csv") as file:
        for line in csv.reader(file, delimiter=";"):
            name = line[0]
            task_number = line[1]
            points = int(line[2])
            end_time = datetime.strptime(line[3], "%H:%M")
            difference = end_time - start_time_dic[name] 
            if difference > timedelta(hours=3):
                continue
            else:
                if name not in exercise_dictionary:
                    exercise_dictionary[name] = {}
                if task_number not in exercise_dictionary[name]:
                    exercise_dictionary[name][task_number] = points
                else:
                    if points > exercise_dictionary[name][task_number]:
                        exercise_dictionary[name][task_number] = points
    for name, dictionary in exercise_dictionary.items():
        total_points = 0
        for task, points in dictionary.items():
            total_points += points
        final_dictionary[name] = total_points
    return final_dictionary