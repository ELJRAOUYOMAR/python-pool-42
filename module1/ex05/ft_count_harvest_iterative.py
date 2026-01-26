def ft_count_harvest_iterative() -> None:
    nbre = int(input("Days until harvest: "))
    
    for i in range(1, nbre + 1):
        print(f'Day {i}')
    
    print("Harvest time!")

# ft_count_harvest_iterative()