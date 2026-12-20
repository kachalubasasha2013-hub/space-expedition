from resources import Resource


def sort_by_value_desc(resources: list[Resource]) -> list[Resource]:
    return sorted(resources, key=lambda r: r.value, reverse=True)


def filter_high_value(resources: list[Resource], min_value: int = 100) -> list[Resource]:
    return list(filter(lambda r: r.value >= min_value, resources))


def get_resource_names(resources: list[Resource]) -> list[str]:
    return list(map(lambda r: r.name, resources))


def light_resources(resources: list[Resource], max_weight: int = 10) -> list[Resource]:
    return [r for r in resources if r.weight <= max_weight]


def count_by_name(resources: list[Resource]) -> dict[str, int]:
    return {name: sum(1 for r in resources if r.name == name) for name in {r.name for r in resources}}


def total_cargo_value(resources: list[Resource]) -> int:
    return sum(r.value for r in resources)


def top_resources(resources: list[Resource], limit: int = 3) -> list[Resource]:
    return sorted(resources, key=lambda r: r.value, reverse=True)[:limit]


def build_report(
    ship,
    planets_visited: int,
    planets_explored: int,
    resources_collected: int,
    research_points: int,
) -> str:
    items = ship.cargo.items
    total_value = total_cargo_value(items)
    top_3 = top_resources(items, 3)
    score = total_value + research_points

    lines = [
        "EXPEDITION REPORT",
        f"Ship: {ship.name}",
        f"Ship type: {ship.__class__.__name__}",
        f"Planets visited: {planets_visited}",
        f"Planets explored: {planets_explored}",
        f"Resources collected: {resources_collected}",
        f"Total resource value: {total_value}",
        f"Research points: {research_points}",
        f"Remaining HP: {ship.hp}/{ship.max_hp}",
        f"Remaining fuel: {ship.fuel}/{ship.max_fuel}",
        f"Cargo weight: {ship.cargo.get_total_weight()}/{ship.capacity}",
        "TOP 3 RESOURCES:",
    ]
    if top_3:
        for i, res in enumerate(top_3, start=1):
            lines.append(f"{i}. {res.name} {res.value}")
    else:
        lines.append("None")
    lines.append(f"Expedition score: {score}")
    return "\n".join(lines)
# Analytics module verified
