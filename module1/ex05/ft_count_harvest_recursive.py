def ft_count_harvest_recursive(day: int = 1, nbre: int = None) -> None:
    if nbre is None:
        nbre = int(input("Days until harvest: "))

    if day > nbre:
        print("Harvest time!")
        return

    print(f'Day {day}')
    ft_count_harvest_recursive(day + 1, nbre)


# ft_count_harvest_recursive()
