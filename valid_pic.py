import datetime
def is_it_valid(pic: str):
    if len(pic) > 11:
        return False
    day = pic[:2]
    month = pic[2:4]
    year = pic[4:6]
    century = pic[6]
    personal_identifier = pic[7:10]
    control = pic[-1]
    standard = "0123456789ABCDEFHJKLMNPRSTUVWXY"
    if century == "+":
        year_of_birth = int("18"+year)
    elif century == "-":
        year_of_birth = int("19"+year)
    elif century == "A":
        year_of_birth = int("20"+year)
    try:
        datetime.datetime(year_of_birth,int(month),int(day))
    except ValueError:
        return False
    date_of_birth_plus_identifier = int(str(day) + str(month) + str(year) + personal_identifier) % 31
    if control != standard[date_of_birth_plus_identifier]:
        return False
    return True

