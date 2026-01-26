def ft_seed_inventory(type: str = None, quantity:int = None, unit:str = None) -> None:
    if type is None or quantity is None or unit is None:
        print("unavailable")
        return 
    print(f'{type} seeds: {quantity} {unit} available')

ft_seed_inventory()
ft_seed_inventory("tomato", 15, "packets")
ft_seed_inventory("carrot", 8, "grams")
