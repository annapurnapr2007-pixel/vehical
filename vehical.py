parking_slots = 5
parked_vehicles = []

while True:
    print("\n--- VEHICLE PARKING SYSTEM ---")
    print("1. Park Vehicle")
    print("2. Display Vehicles")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        if len(parked_vehicles) < parking_slots:
            vehicle = input("Enter vehicle number: ")
            parked_vehicles.append(vehicle)
            print("Vehicle parked successfully")
        else:
            print("Parking is full")

    elif choice == 2:
        print("Parked Vehicles:", parked_vehicles)
        print("Available Slots:", parking_slots - len(parked_vehicles))

    elif choice == 3:
        print("Wel come" )
        break

    else:
        print("Invalid choice")