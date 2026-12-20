from dataclasses import dataclass
import random
from typing import Iterator

from resources import RESOURCE_CATALOG, Resource


@dataclass
class Planet:
    name: str
    planet_type: str
    danger: int
    research_points: int
    explored: bool = False


PLANET_CATALOG: list[dict] = [
    {"name": "Mars Prime", "planet_type": "Desert", "danger": 10, "research_points": 15},
    {"name": "Ice World", "planet_type": "Ice", "danger": 15, "research_points": 25},
    {"name": "Volcanus", "planet_type": "Volcanic", "danger": 30, "research_points": 40},
    {"name": "Green Nova", "planet_type": "Forest", "danger": 5, "research_points": 10},
    {"name": "Crystal Moon", "planet_type": "Crystal", "danger": 20, "research_points": 35},
    {"name": "Dark Planet", "planet_type": "Unknown", "danger": 40, "research_points": 60},
]


def planet_generator() -> Iterator[Planet]:
    while True:
        data = random.choice(PLANET_CATALOG)
        yield Planet(**data)


def resource_generator() -> Iterator[Resource]:
    while True:
        data = random.choice(RESOURCE_CATALOG)
        yield Resource(**data)