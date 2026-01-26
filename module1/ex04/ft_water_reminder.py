def ft_water_reminder() -> None:
    while True:
        try:
            plant_age = int(input("Days since last watering: "))
        except ValueError:
                    print("should be a valid number")
        except EOFError:
                print("EOF detected...")
                break;
        except KeyboardInterrupt:
            print("program interepted")
            break;
        else:
            print("Water the plants!" if plant_age > 2 else "Plants are fine")
            break;

# ft_water_reminder()