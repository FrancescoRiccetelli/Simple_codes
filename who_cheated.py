import csv
from datetime import datetime,timedelta
def cheaters():
    start_time_dic = {}
    end_time_dic = {}
    cheaters_list = []
    with open("start_times.csv") as file:
        for line in csv.reader(file, delimiter = ";"):
            name = line[0]
            time = datetime.strptime(line[1], "%H:%M")
            start_time_dic[name] = time
    with open("submissions.csv") as file2:
        for line in csv.reader(file2, delimiter= ";"):
            name = line[0]
            end_time_dic[name] = []
    with open("submissions.csv") as file3:
        for line in csv.reader(file3, delimiter= ";"):
            name = line[0]
            end_time = datetime.strptime(line[3], "%H:%M")
            if name in end_time_dic:
                end_time_dic[name].append(end_time)
    for name, times in end_time_dic.items():
        if name in start_time_dic:
            for time in times:
                difference = time - start_time_dic[name] 
                if difference > timedelta(hours=3):
                    if name not in cheaters_list:
                        cheaters_list.append(name)
    return cheaters_list
