from pydantic import BaseModel
from typing import List, Tuple


class Owners(BaseModel):
    name: str
    address: str
    latitude: float
    longitude: float
    hourly_rate: float
    cameras: List[str]
    slots: List[List[int]]