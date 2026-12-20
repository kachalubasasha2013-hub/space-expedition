from resources import CargoHold


class SpaceShip:
    ships_created: int = 0
    fuel_per_travel: int = 15

    def __init__(self, name: str, max_hp: int, max_fuel: int, capacity: int):
        self.name = name
        self.max_hp = max_hp
        self.max_fuel = max_fuel
        self._hp = max_hp
        self._fuel = max_fuel
        self.cargo = CargoHold(capacity)
        self.bonus_research_points = 0
        SpaceShip.ships_created += 1

    @property
    def hp(self) -> int:
        return self._hp

    @hp.setter
    def hp(self, value: int) -> None:
        self._hp = max(0, min(self.max_hp, int(value)))

    @property
    def fuel(self) -> int:
        return self._fuel

    @fuel.setter
    def fuel(self, value: int) -> None:
        self._fuel = max(0, min(self.max_fuel, int(value)))

    @property
    def capacity(self) -> int:
        return self.cargo.capacity

    @capacity.setter
    def capacity(self, value: int) -> None:
        self.cargo.capacity = max(0, int(value))

    def travel(self) -> bool:
        if self.fuel < self.fuel_per_travel:
            return False
        self.fuel -= self.fuel_per_travel
        return True

    def take_damage(self, amount: int) -> None:
        self.hp -= max(0, amount)

    def repair(self, amount: int) -> None:
        self.hp += max(0, amount)

    def refuel(self, amount: int) -> None:
        self.fuel += max(0, amount)

    def is_operational(self) -> bool:
        return self.hp > 0

    def special(self) -> str:
        return "No special ability."

    def __str__(self) -> str:
        return (
            f"{self.__class__.__name__} '{self.name}' | "
            f"HP: {self.hp}/{self.max_hp} | Fuel: {self.fuel}/{self.max_fuel} | "
            f"Cargo: {self.cargo.get_total_weight()}/{self.capacity}"
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}(name={self.name!r}, hp={self.hp}, "
            f"fuel={self.fuel}, capacity={self.capacity})"
        )


class Scout(SpaceShip):
    fuel_per_travel = 10

    def __init__(self, name: str):
        super().__init__(name=name, max_hp=80, max_fuel=150, capacity=50)

    def special(self) -> str:
        before = self.fuel
        self.refuel(15)
        return f"Scout boost: restored {self.fuel - before} fuel."


class CargoShip(SpaceShip):
    fuel_per_travel = 20

    def __init__(self, name: str):
        super().__init__(name=name, max_hp=150, max_fuel=100, capacity=200)

    def special(self) -> str:
        self.capacity += 10
        return f"Cargo expansion: capacity increased to {self.capacity}."


class ResearchShip(SpaceShip):
    fuel_per_travel = 15

    def __init__(self, name: str):
        super().__init__(name=name, max_hp=100, max_fuel=120, capacity=100)

    def special(self) -> str:
        self.bonus_research_points += 20
        return "Research scan: +20 bonus research points."


SHIP_TYPES: dict[str, type[SpaceShip]] = {
    "1": Scout,
    "2": CargoShip,
    "3": ResearchShip,
}


def create_ship(choice: str, name: str) -> SpaceShip | None:
    ship_cls = SHIP_TYPES.get(choice)
    if ship_cls is None:
        return None
    return ship_cls(name)