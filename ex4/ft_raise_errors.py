def check_plant_health(plant_name, water_level, sunlight_hours) -> str:
    try:
        if plant_name is None or plant_name == "":
            raise ValueError("Error: Plant name cannot be empty!")
        elif water_level < 1:
            raise ValueError(f"Error: Water level {water_level} "
                             "is too low (min 1)")
        elif water_level > 10:
            raise ValueError(f"Error: Water level {water_level} "
                             "is too high (max 10)")
        elif sunlight_hours < 2:
            raise ValueError(f"Error: Sunlight hours {sunlight_hours} "
                             "is too low (min 2)")
        elif sunlight_hours > 12:
            raise ValueError(f"Error: Sunlight hours {sunlight_hours} "
                             "is too high (max 12)")
        else:
            return f"Plant '{plant_name}' is healthy!"
    except ValueError as error:
        return error


def test_plant_checks() -> None:
    print("Testing good value...")
    print(check_plant_health("tomato", 5, 5))
    print()
    print("Testing empty plant name...")
    print(check_plant_health(None, 5, 5))
    print()
    print("Testing low water...")
    print(check_plant_health("tomato", 0, 5))
    print()
    print("Testing high water...")
    print(check_plant_health("tomato", 100, 5))
    print()
    print("Testing low sunlight...")
    print(check_plant_health("tomato", 5, 0))
    print()
    print("Testing high sunlight...")
    print(check_plant_health("tomato", 5, 100))


if __name__ == "__main__":
    print("=== Garden Plant Health Checker ===")
    print()
    test_plant_checks()
    print()
    print("All error tests completed!")
