from pydantic import BaseModel
from typing import Optional, List, Literal, Tuple

SUPPORTED_COMMAND_TYPES = [
    "START_MISSION",
    "LOAD_MISSION",
    "RTL",
    "LAND",
    "PAUSE_MISSION",
]

class PathRequest(BaseModel):
    drone_current_coordinates: bool
    lon: Optional[float] = None
    lat: Optional[float] = None


class PathResponse(BaseModel):
    start_lon: float
    start_lat: float


class TelemetryResponse(BaseModel):
    battery_percentage: float
    system_up_time: int
    lon: float
    lat: float
    gps_fix: str
    heading: float
    pitch:float
    roll:float
    altitude:float
    connectivity_strength:str
    gps_satellite_count:int
    

class SendCommandRequest(BaseModel):
    command_type: Literal[SUPPORTED_COMMAND_TYPES]
    waypoints: Optional[List[Tuple[int]]] = None


class SendCommandResponse(BaseModel):
    status:str
    error:Optional[str]


class SendCommandDroneRequest(BaseModel):
    command_type: Literal[SUPPORTED_COMMAND_TYPES]
    waypoints: Optional[List[Tuple[int]]] = None

