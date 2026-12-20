from expedition import Expedition
from ships import create_ship


def _prompt_ship_choice() -> str:
    while True:
        print("Select spaceship:")
        print("1 - Scout")
        print("2 - CargoShip")
        print("3 - ResearchShip")
        choice = input("Select spaceship: ").strip()
        if choice in {"1", "2", "3"}:
            return choice
        print("Invalid ship type. Please enter 1, 2, or 3.")


def main() -> None:
    name = input("Enter spaceship name: ").strip() or "Enterprise"
    choice = _prompt_ship_choice()

    ship = create_ship(choice, name)
    if ship is None:
        print("Failed to create spaceship.")
        return

    expedition = Expedition(ship)
    print(f"{ship.__class__.__name__} {ship.name} created!")
    print(ship)

    while True:
        print(
            "\nSPACE EXPEDITION\n"
            "1. Travel to a new planet\n"
            "2. Explore current planet\n"
            "3. Show spaceship status\n"
            "4. Show cargo hold\n"
            "5. Use resource\n"
            "6. Use special ability\n"
            "7. Show expedition statistics\n"
            "0. Finish expedition"
        )
        action = input("Select action: ").strip()

        if action == "1":
            expedition.travel()
        elif action == "2":
            expedition.explore_planet()
            if not ship.is_operational():
                print("Spaceship destroyed. Ending expedition.")
                break
        elif action == "3":
            print(ship)
        elif action == "4":
            ship.cargo.show_resources()
        elif action == "5":
            expedition.use_resource()
        elif action == "6":
            expedition.use_special()
        elif action == "7":
            print(expedition.report())
        elif action == "0":
            break
        else:
            print("Invalid menu option.")

    print("\n" + expedition.report())


if __name__ == "__main__":
    main()