def ft_garden_summary() ->None:
    try:
        name = str(input("Enter garden name: "))
        plant_nbre = int(input("Enter number of plants: "))
    except ValueError:
        print("name must be string and number is integer")
    else:
        print(f'Garden: {name}\nPlants: {plant_nbre}\nStatus: Growing well!')


# ft_garden_summary()