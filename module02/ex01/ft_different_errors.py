#!/usr/bin/env python3
""" catch garden operations errors separately together """


def garden_operations(operation_type):
    """
    Function that can trigger different types of errors based on operation_type
    """
    if operation_type == "value":
        number = int("abc")
    elif operation_type == "zero":
        result = 10 / 0    
    elif operation_type == "file":
        with open("missing.txt", "r") as f:
            content = f.read()    
    elif operation_type == "key":
        plants = {"rose": 5, "tulip": 3}
        count = plants["missing_plant"]

def test_error_types():
    """
    Function that tests each error type and demonstrates error handling
    """
    print("=== Garden Error Types Demo ===\n")
    
    print("Testing ValueError...")
    try:
        garden_operations("value")
    except ValueError as e:
        print(f"Caught ValueError: {e}\n")
    
    print("Testing ZeroDivisionError...")
    try:
        garden_operations("zero")
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}\n")
    
    print("Testing FileNotFoundError...")
    try:
        garden_operations("file")
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: No such file 'missing.txt'\n")
    
    print("Testing KeyError...")
    try:
        garden_operations("key")
    except KeyError as e:
        print(f"Caught KeyError: {e}\n")
    
    # Test 5: Multiple errors with one except block
    print("Testing multiple errors together...")
    try:
        # Try different operations that might fail
        choice = "value"  # Change this to test different errors
        garden_operations(choice)
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Caught an error, but program continues!\n")
    
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()