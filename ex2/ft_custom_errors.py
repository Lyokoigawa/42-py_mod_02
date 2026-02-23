class GardenError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        return f"Caught a GardenError: {self.message}"


class PlantError(GardenError):
    def __init__(self, message: str) -> None:
        super().__init__(message)

    def __str__(self) -> str:
        return f"Caught a PlantError: {self.message}"


class WaterError(GardenError):
    def __init__(self, message: str) -> None:
        super().__init__(message)

    def __str__(self) -> str:
        return f"Caught a WaterError: {self.message}"
    

def test_plant_error() -> str:
    try:
        raise PlantError("The tomato plant is wilting!")
    except (PlantError) as error:
        print(error)


def test_water_error() -> str:
    try:
        raise WaterError("The tomato plant is wilting!")
    except (WaterError) as error:
        print(error)


def test_garden_error() -> str:
    try:
        raise GardenError("The tomato plant is wilting!")
    except GardenError as error:
        print(error)
    try:
        raise GardenError("Not enough water in the tank!")
    except GardenError as error:
        print(error)


def test_errors() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    print("Testing PlantError...")
    test_plant_error()
    print()
    print("Testing WaterError...")
    test_water_error()
    print()
    print("Testing GardenError...")
    test_garden_error()
    print()
    print("All custom errors types work correctly!")

if __name__ == "__main__":
    test_errors()
