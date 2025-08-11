
def get_station_data(filename: str):
    stations = {}
    with open(filename) as file:
        for line in file:
            line = line.replace("\n","")
            parts = line.split(";")
            lon = parts[0]
            lat = parts[1]
            name = parts[3]
            for part in parts:
                if lon == "Longitude":
                    continue
                else:    
                    stations[name] = (float(lon), float(lat))
        return stations

def distance(stations: dict, station1: str, station2: str):
    import math
    if station1 in stations and station2 in stations:
        lon1 = stations[station1][0]
        lat1 = stations[station1][1]
        lon2 = stations[station2][0]
        lat2 = stations[station2][1]
    x_km = (lon1 - lon2) * 55.26
    y_km = (lat1 - lat2) * 111.2
    distance_km = math.sqrt(x_km**2 + y_km**2)
    return distance_km 

def greatest_distance(stations: dict):
    import math
    big = 0
    g_station1 = ""
    g_station2 = ""
    greatest = ()
    for name1 in stations:
        lon1 = stations[name1][0]
        lat1 = stations[name1][1]
        for name2 in stations:
            lon2 = stations[name2][0]
            lat2 = stations[name2][1]
            x_km = (lon1 - lon2) * 55.26
            y_km = (lat1 - lat2) * 111.2
            distance_km = math.sqrt(x_km**2 + y_km**2)
            if distance_km > big:
                big = distance_km
                g_station1 = name1
                g_station2 = name2
    greatest = (g_station1, g_station2, big)
    return greatest

