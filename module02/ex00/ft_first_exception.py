#!usr/bin/env python3
"""" temperature from field sensors """


def check_temperature(temp_str):
    """  """
    try:
        print("Testing temperature: " + temp_str)
        temp_int = int(temp_str)

        conditions = {
            lambda t: 0 <= temp_int <= 40: f"Temperature '{temp_int}'°C is perfect for plants!",
            lambda t: temp_int > 40: f"Error: '{temp_int}'°C is too hot for plants (max 40°C)",
            lambda t: temp_int < 0: f"Error: '{temp_int}'°C is too cold for plants (min 0°C)" 
        }

        for condition, action in conditions.items():
            if condition(temp_int):
                print(action + '\n')
                break
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number\n")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===\n")
    check_temperature('25')
    check_temperature('abc')
    check_temperature('100')
    check_temperature('-50')
    print("All tests completed - program didn't crash!")
    