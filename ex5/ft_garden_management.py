class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class Plant:
    def __init__(self, name, water_level, sunlight_level):
        self.name = name
        self.water = water_level
        self.sun = sunlight_level

    def __str__(self) -> str:
        return str.capitalize(self.name)


class GardenManager:
    def __init__(self, curr_tank, tank_limit):
        self.garden = []
        self.tank_limit = tank_limit
        self.curr_tank = curr_tank

    def add_plants(self, plant):
        try:
            if plant.name == "":
                raise PlantError("Error adding plant: "
                                 "Plant name cannot be empty!")
            else:
                self.garden.append(plant)
                print(f"Added {plant.name} successfully")
        except PlantError as error:
            print(error)

    def water_plants(self):
        print("Opening watering system")
        try:
            for p in self.garden:
                if self.curr_tank > 0:
                    p.water += 1
                    self.curr_tank -= 1
                    print(f"{p} is happily dancing in the shower")
                elif p.water > 10:
                    raise PlantError(f"Error: {p} is drowning")
                else:
                    raise WaterError("Error: There is no more water")
        except (PlantError, WaterError) as error:
            print(error)
        finally:
            print("Closing watering system (cleanup)")

    def photosynthesize(self, hours=1):
        print(f"The plants are basking in the sun for {hours} hours")
        try:
            for p in self.garden:
                if p.sun < 13:
                    p.sun += hours
                    print(f"{p} is happily singing under the sun")
                else:
                    raise PlantError("Error: {p} is burning")
        except PlantError as error:
            print(error)
        finally:
            print("The plants are back in the shade")

    def refill(self, amount):
        try:
            if self.curr_tank + amount > self.tank_limit:
                raise WaterError(f"Error: Water overflow "
                                 f"(max {self.tank_limit})")
            else:
                self.curr_tank += amount
                print(f"Filled up {amount} liters in the tank")
                print(f"Current amount of water: {self.curr_tank}")
        except WaterError as error:
            print(error)

    def spend_time(self):
        print("Spent the night talking to the plants")
        try:
            for p in self.garden:
                if p.water - 1 < 0:
                    raise PlantError(f"Error: {p} needs more water "
                                     f"({p}'s current water: {p.water})")
                elif p.sun - 1:
                    raise PlantError(f"Error: {p} needs more sun "
                                     f"({p}'s current sun: {p.sun})")
                else:
                    p.water -= 1
                    p.sun -= 1
                    print(f"{p} slept peacefully, consuming 1 water and 1 sun")
        except PlantError as error:
            print(error)

    def check_plant_health(self):
        try:
            for p in self.garden:
                if p.water < 1:
                    raise PlantError(f"Error checking {p.name}: Water level "
                                     f"{p.water} is too low (min 1)")
                elif p.water > 10:
                    raise PlantError(f"Error checking {p.name}: Water level "
                                     f"{p.water} is too high (max 10)")
                elif p.sun < 2:
                    raise PlantError(f"Error checking {p.name}: Sunlight level"
                                     f" {p.sun} is too low (min 2)")
                elif p.sun > 12:
                    raise PlantError(f"Error checking {p.name}: Sunlight level"
                                     f" {p.sun} is too high (min 12)")
                else:
                    print(f"{p}: healthy (water: {p.water}, sun: {p.sun})")
        except PlantError as error:
            print(error)

    def recovery(self):
        try:
            if self.curr_tank == 0:
                raise GardenError("Caught garden error: No water detected "
                                  "in the tank")
        except GardenError:
            print("Activating recovery system...")
            print("Refilling water tank up to current limit...")
            while self.curr_tank < self.tank_limit:
                self.curr_tank += int(self.tank_limit / 4)
                if self.curr_tank < self.tank_limit:
                    print(f"Refilling water tank... "
                          f"{self.curr_tank}/{self.tank_limit}")
                elif self.curr_tank > self.tank_limit:
                    print(f"Getting rid of excess water... "
                          f"{self.curr_tank}/{self.tank_limit}")
                    self.curr_tank = self.tank_limit
            print(f"Filled {self.tank_limit} liters of water "
                  f"({self.curr_tank}/{self.tank_limit})")
            print("System recovered: ")


def test_garden_management():
    plant_data = [Plant("Sunflower", 5, 5),
                  Plant("Peashooter", 10, 6),
                  Plant("", 7, 0)]
    garden = GardenManager(2, 11)
    print("Adding plants to garden...")
    for p in plant_data:
        garden.add_plants(p)
    print()
    print("Watering plants...")
    garden.water_plants()
    print()
    print("Checking plant health...")
    garden.check_plant_health()
    print()
    print("Testing error recovery...")
    garden.recovery()


if __name__ == "__main__":
    print("=== Garden Management System ===")
    print()
    test_garden_management()
    print()
    print("Garden management system test complete!")
