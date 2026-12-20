import random

from analytics import build_report
from decorators import log_action, timer
from planets import Planet, planet_generator, resource_generator
from resources import Resource
from ships import SpaceShip


class Expedition:
    def __init__(self, ship: SpaceShip):
        self.ship = ship
        self._planets = planet_generator()
        self._resources = resource_generator()
        self.current_planet: Planet | None = None
        self.planets_visited = 0
        self.planets_explored = 0
        self.resources_collected = 0
        self.research_points = 0
        self.special_available = False

    @log_action("EXPEDITION")
    def travel(self) -> bool:
        if not self.ship.travel():
            print("Not enough fuel to travel!")
            return False

        self.current_planet = next(self._planets)
        self.planets_visited += 1
        self.special_available = True
        print(f"Traveling to {self.current_planet.name} ({self.current_planet.planet_type})...")
        print(
            f"Fuel consumed: {self.ship.fuel_per_travel} | "
            f"Remaining fuel: {self.ship.fuel}/{self.ship.max_fuel}"
        )
        return True

    @log_action("EXPEDITION")
    @timer
    def explore_planet(self) -> None:
        if self.current_planet is None:
            print("Travel to a planet first.")
            return
        if self.current_planet.explored:
            print(f"{self.current_planet.name} has already been explored.")
            return

        planet = self.current_planet
        planet.explored = True
        self.planets_explored += 1

        damage = random.randint(0, planet.danger)
        self.ship.take_damage(damage)
        print(f"Exploring {planet.name}... Danger level: {planet.danger} | Hull damage: {damage}")

        if not self.ship.is_operational():
            print("Hull destroyed! Expedition failed.")
            return

        self.research_points += planet.research_points
        print(f"Research points earned: {planet.research_points}")

        count = random.randint(1, 3)
        found: list[Resource] = []
        for _ in range(count):
            res = next(self._resources)
            found.append(res)
            if self.ship.cargo.add_resource(res):
                self.resources_collected += 1
            else:
                print(f"Cargo full, skipped {res.name}.")

        print("Resources found:", ", ".join(r.name for r in found))

    def use_resource(self) -> None:
        usable = [r for r in self.ship.cargo.items if r.name in ("Fuel Cell", "Repair Kit")]
        if not usable:
            print("No usable resources (Fuel Cell / Repair Kit) in cargo.")
            return

        for i, res in enumerate(usable, start=1):
            print(f"{i}. {res}")

        choice = input("Select resource number (or Enter to cancel): ").strip()
        if not choice.isdigit():
            return
        idx = int(choice) - 1
        if not (0 <= idx < len(usable)):
            print("Invalid selection.")
            return

        res = usable[idx]
        if res.name == "Fuel Cell":
            self.ship.refuel(25)
            self.ship.cargo.remove_resource(res)
            print("Used Fuel Cell (+25 fuel).")
        elif res.name == "Repair Kit":
            self.ship.repair(30)
            self.ship.cargo.remove_resource(res)
            print("Used Repair Kit (+30 HP).")

    def use_special(self) -> None:
        if not self.special_available:
            print("Special ability is only available once after a successful travel.")
            return
        message = self.ship.special()
        self.special_available = False
        print(message)

    def report(self) -> str:
        total_research = self.research_points + self.ship.bonus_research_points
        return build_report(
            ship=self.ship,
            planets_visited=self.planets_visited,
            planets_explored=self.planets_explored,
            resources_collected=self.resources_collected,
            research_points=total_research,
        )