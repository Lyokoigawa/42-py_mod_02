def water_plants(plant_list) -> None:
    print("Opening watering system")
    try:
        for p in plant_list:
            if type(p) is str:
                print(f"watering {p}")
            else:
                raise Exception(f"Error: Cannot water {p} - Invalid plant!")
    except Exception as error:
        print(error)
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system() -> None:
    plants = ["tomato", "lettuce", "carrots"]
    print("Testing normal watering...")
    water_plants(plants)
    print("Watering completed sucessfully!")
    print()
    plants = ["tomato", None, "carrots"]
    print("Testing with error...")
    water_plants(plants)


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    print()
    test_watering_system()
    print()
    print("Cleanup always happens, even with errors!")
