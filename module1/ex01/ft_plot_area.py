def ft_plot_area():
    while True:
        try:
            length = int(input("Enter length: "))
            width = int(input("Enter width: "))
        except ValueError:
            print("\nthat was no valid number, try again...")
        except ZeroDivisionError:
            print("division by zero")
        except KeyboardInterrupt:
            print("\nprogram interepted...")
        except EOFError:
            print("\nEOF detected, Exiting gracefully.")
            break;
        else:
            print(f'Plot area: {length * width}')
            break
        # finally:
        #     print("executing finally clause")
    
# ft_plot_area()