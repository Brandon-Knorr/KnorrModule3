# Brandon Knorr
# Mod 3 Assignment
# Vacation Planner
# 2/09/26


def get_menu_option():
    print("\nVacation Planner:")
    print("        1. Add a stop")
    print("        2. List current stops")
    print("        3. Clear all stops")
    print("        4. End the program")
    
   
    choice = int(input("        Choose an option: "))
    return choice



 # This list will hold the vacation destinations
stops = []
    
while True:
    option = get_menu_option()

    if option == 1:
            new_stop = input("\nAdd a stop: ")
            stops.append(new_stop)

    elif option == 2:
            print("\nStops:")
            if len(stops) == 0:
                print("        There are no stops.")
            else:
                for stop in stops:
                    print(f"        {stop}")

    elif option == 3:
            stops = []
            print("\nStops have been cleared")
    
    elif option == 4:
            print("Have a good vacation!")
            break
    
    else:
            print("Invalid selection, please try again.")

