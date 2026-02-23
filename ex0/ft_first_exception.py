def check_temperature(temp_str: str) -> int:
    try:
        temp = int(temp_str)
        if temp < 0:
            print(f"Error: {temp}°C is too cold for plants (min 0°C)")
        elif temp > 40:
            print(f"Error: {temp}°C is too hot for plants (max 40°C)")
        else:
            print(f"Temperature {temp}°C is perfect for plants!")
            return temp
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number")


def test_temperature_input() -> None:
    print("=== Garden Temperature Checker ===\n")
    test_temp = "25"
    print(f"Testing temperature: {test_temp}")
    check_temperature(test_temp)
    print()
    test_temp = "abc"
    print(f"Testing temperature: {test_temp}")
    check_temperature(test_temp)
    print()
    test_temp = "100"
    print(f"Testing temperature: {test_temp}")
    check_temperature(test_temp)
    print()
    test_temp = "-50"
    print(f"Testing temperature: {test_temp}")
    check_temperature(test_temp)
    print()
    print("All tests completed - program didn't crash!")


test_temperature_input()
