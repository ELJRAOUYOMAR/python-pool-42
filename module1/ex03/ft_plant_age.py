def ft_plant_age() -> None:
    while True:
        try:
            plant_age = int(input("Enter plant age in days: "))
        except ValueError:
                    print("should be a valid number")
        except EOFError:
                print("EOF detected...")
                break;
        except KeyboardInterrupt:
            print("program interepted")
            break;
        else:
            print("Plant is ready to harvest!" if plant_age > 60 else "Plant needs more time to grow.")
            break;

# ft_plant_age()