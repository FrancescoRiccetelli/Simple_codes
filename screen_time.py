from datetime import datetime,timedelta
dic = {}
filename = input("Filename: ")
starting_date = input("Starting date: ")
st_date = datetime.strptime(starting_date, "%d.%m.%Y")
st_date_iniziale = st_date
tot_minutes = 0
days = int(input("How many days: "))
print("Please type in screen time in minutes on each day (TV computer mobile):")
for i in range(days):
    scr_time = input(f"Screen time {st_date.strftime('%d.%m.%Y')}: ")
    list_of_min = scr_time.split()
    dic[st_date.strftime("%d.%m.%Y")] = list_of_min
    for item in list_of_min:
        tot_minutes += int(item)
    st_date += timedelta(days=1)
average = tot_minutes/days
st_date -= timedelta(days=1)
print(f"Data stored in {filename}")
with open(filename, "w") as file:
    file.write(f"Time period: {st_date_iniziale.strftime('%d.%m.%Y')}-{st_date.strftime('%d.%m.%Y')}\n")
    file.write(f"Total minutes: {tot_minutes}\n")
    file.write(f"Average minutes: {average}\n")
    for date, times in dic.items():
        row = f"{date}: " + "/".join(times) + "\n"
        file.write(row)