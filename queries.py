from dataclasses import dataclass
from enum import Enum, auto

from sql_queries import SQL_QUERIES_RAW

class TickType(Enum):
    Reliable = auto()
    NeedsInterpolation = auto()
    ZeroDefault = auto()
    ZeroDefaultInterpolate = NeedsInterpolation | ZeroDefault 

@dataclass
class QueryInfoStruct:
    name: str
    tickType: TickType
    sqlQuery: str

QUERY_INFO_LIST = [
    QueryInfoStruct("patrons", TickType.NeedsInterpolation, SQL_QUERIES_RAW["patrons"]),
    QueryInfoStruct("lane_guardians", TickType.NeedsInterpolation, SQL_QUERIES_RAW["lane_guardians"]),
    QueryInfoStruct("walkers", TickType.NeedsInterpolation, SQL_QUERIES_RAW["walkers"]),
    QueryInfoStruct("base_guardians", TickType.NeedsInterpolation, SQL_QUERIES_RAW["base_guardians"]),
    QueryInfoStruct("shrines", TickType.NeedsInterpolation, SQL_QUERIES_RAW["shrines"]),
    QueryInfoStruct("midboss", TickType.NeedsInterpolation, SQL_QUERIES_RAW["midboss"]),
    QueryInfoStruct("rift", TickType.NeedsInterpolation, SQL_QUERIES_RAW["rift"]),
    QueryInfoStruct("troopers", TickType.ZeroDefault, SQL_QUERIES_RAW["troopers"]),
    QueryInfoStruct("amber_players", TickType.Reliable, SQL_QUERIES_RAW["amber_players"]),
    QueryInfoStruct("sapphire_players", TickType.Reliable, SQL_QUERIES_RAW["sapphire_players"]),
]

QUERY_INFO_MAP = {QUERY_INFO_LIST[x].name : QUERY_INFO_LIST[x] for x in range(len(QUERY_INFO_LIST))}
