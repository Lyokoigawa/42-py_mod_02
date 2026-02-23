def garden_operations(test: int) -> None:
    if test == 0:
        try:
            int("abc")
        except ValueError:
            return "Caught value error: invalid literal for int()"
    elif test == 1:
        try:
            temp = 2 / 0
        except ZeroDivisionError:
            return "Caught ZeroDivisionError: division by zero"
    elif test == 2:
        try:
            open("missing.txt")
        except FileNotFoundError:
            return "Caught FileNotFoundError: No such file 'missing.txt'"
    elif test == 3:
        try:
            temp = {}
            temp["missing\\_plant"]
        except KeyError:
            return "Caught KeyError: 'missing\\_plant'"
    else:
        try:
            int("abc")
            test = 2 / 0
        except (ValueError, KeyError, ZeroDivisionError, FileNotFoundError):
            return "Caught an error, but program still continues!"
        

def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    tests = [0, 1, 2, 3, 4]
    for i in tests:
        if i == 0:
            print("Testing ValueError...")
        elif i == 1:
            print("Testing ZeroDivisionError...")
        elif i == 2:
            print("Testing FileNotFoundError...")
        elif i == 3:
            print("Testing KeyError...")
        else:
            print("Testing multiple errors together...")
        print(garden_operations(i))
        print()
    print("All error types tested successfully!")


test_error_types()
