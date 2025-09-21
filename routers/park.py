from fastapi import APIRouter
from models import Owners
from database import collection_name
from utils.utils import find_nearest_owners
from utils.camera import findSlots
from bson import ObjectId
from time import time



router = APIRouter(
    prefix="/park",
    tags=["park"]
)



@router.post("/")
async def create_owner(owner: Owners):
    new_owner = dict(owner)
    new_owner["created_at"] = int(time())
    collection_name.insert_one(new_owner)


@router.get("/{lat}/{long}")
async def get_nearest_lat_long(lat:float, long:float):
    id_lat_lon = [(owner['_id'], owner['latitude'], owner['longitude']) for owner in collection_name.find()]

    nearest_ids = await find_nearest_owners(id_lat_lon, lat, long)
    return_data = []
    for id in nearest_ids:
        slots = await findSlots( collection_name.find_one( {"_id": ObjectId(id)} )["cameras"] )

        if slots is not None:
            owner = collection_name.find_one({"_id": ObjectId(id)})
            return_data.append({
                "id": id,
                "latitude": owner["latitude"],
                "longitude": owner["longitude"],
                "slots": slots
            })
    return return_data