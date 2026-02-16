#!/usr/bin/env python3 
""" types of raise  with examples """

def set_age(age):
    """
    simple raise.
    used to signal a specific error when a condition isn't met.
    """
    if age < 0:
        raise("Age cannot be negative.")
    return 0
    

def divition_logic(num):
    """
    re-rise error
    used to catch the error to print a 'middle-man' messae,
    then lets the error continue on its way
    """
    try:
        return num / 0
    except ZeroDivisionError:
        print("log: we caught a divition by zero here.")
        raise   # this re-raise the exact same error that just heppened



if __name__ == '__main__':
    try:
        set_age(-3)
    except TypeError:
        print("error:")
    
    # divition_logic(10)