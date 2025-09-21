from math import radians, cos, sqrt

def individual_serial(owner) -> dict:
    return {
        "id": str(owner["_id"]),
        "name": owner['name'],
        "address": owner['address'],
        "latitude": owner['latitude'],
        "longitude": owner['longitude'],
        "hourly_rate": owner['hourly_rate'],
        "created_at": owner['created_at'],
        "cameras": owner['cameras'],
        "slots": owner['slots']
    }

def calculate_flat_distance(lat1, lon1, lat2, lon2):
    lat_diff = (lat2 - lat1) * 111320
    lon_diff = (lon2 - lon1) * 111320 * cos(radians(lat1))
    dis = sqrt(lat_diff ** 2 + lon_diff ** 2)
    return dis


async def find_nearest_owners(id_lat_lon: list, lat: float, lon: float):
    nearest_ids = []
    for _id, alat, alon in id_lat_lon:
        if calculate_flat_distance(alat, alon, lat, lon) <= 1000:
            nearest_ids.append( str(_id) )
    return nearest_ids