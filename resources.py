from dataclasses import dataclass


@dataclass
class Resource:
    name: str
    weight: int
    value: int
    rarity: str

    def __str__(self) -> str:
        return f"{self.name} ({self.rarity}, {self.weight}kg, {self.value} pts)"

    def __repr__(self) -> str:
        return (
            f"Resource(name={self.name!r}, weight={self.weight!r}, "
            f"value={self.value!r}, rarity={self.rarity!r})"
        )


RESOURCE_CATALOG: list[dict] = [
    {"name": "Iron", "weight": 10, "value": 20, "rarity": "Common"},
    {"name": "Titanium", "weight": 15, "value": 50, "rarity": "Uncommon"},
    {"name": "Crystal", "weight": 5, "value": 100, "rarity": "Rare"},
    {"name": "Fuel Cell", "weight": 8, "value": 40, "rarity": "Common"},
    {"name": "Repair Kit", "weight": 10, "value": 60, "rarity": "Uncommon"},
    {"name": "Alien Artifact", "weight": 3, "value": 300, "rarity": "Legendary"},
]


class CargoHold:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.items: list[Resource] = []

    def get_total_weight(self) -> int:
        return sum(item.weight for item in self.items)

    def get_total_value(self) -> int:
        return sum(item.value for item in self.items)

    def add_resource(self, resource: Resource) -> bool:
        if self.get_total_weight() + resource.weight > self.capacity:
            return False
        self.items.append(resource)
        return True

    def remove_resource(self, resource: Resource) -> bool:
        if resource not in self.items:
            return False
        self.items.remove(resource)
        return True

    def show_resources(self) -> None:
        if not self.items:
            print("Cargo hold is empty.")
            return
        for i, item in enumerate(self.items, start=1):
            print(f"{i}. {item}")