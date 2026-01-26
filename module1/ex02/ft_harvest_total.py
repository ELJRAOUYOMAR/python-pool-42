def sum_nbrs(*args:int) -> int:
    return sum(args)

    
def ft_harvest_total() -> None:
    while True:
        try:
            day_1 = int(input("Day 1 harvest: "))
            day_2 = int(input("Day 2 harvest: "))
            day_3 = int(input("Day 3 harvest: "))
        except ValueError:
                print("should be a valid number")
        except EOFError:
                print("EOF detected...")
                break;
        except KeyboardInterrupt:
            print("program interepted")
            break;
        else:
            print(f'Total harvest: {sum_nbrs(day_1, day_2, day_3)}')
            break;


# ft_harvest_total()