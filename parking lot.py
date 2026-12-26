# Interactive Smart Parking Lot System

TOTAL_FLOORS = 4
MAX_CAPACITY = 5

# Built dynamically
parking_lot = {floor: [] for floor in range(TOTAL_FLOORS)}


def normalize_reg(reg_number):
    """Clean up whitespace and casing so inputs match consistently."""
    if not isinstance(reg_number, str):
        return ""
    return reg_number.strip().upper()


def get_car_floor(reg_number):
    reg_number = normalize_reg(reg_number)
    if not reg_number:
        return None

    for floor in range(TOTAL_FLOORS):
        if reg_number in parking_lot[floor]:
            return floor
    return None


def park_car(reg_number):
    reg_number = normalize_reg(reg_number)
    if not reg_number:
        print("❌ Registration number cannot be empty!")
        return None

    existing_floor = get_car_floor(reg_number)
    if existing_floor is not None:
        print(f"❌ Car {reg_number} is already parked on Floor {existing_floor}!")
        return None

    # Park on the lowest available floor
    for floor in range(TOTAL_FLOORS):
        if len(parking_lot[floor]) < MAX_CAPACITY:
            parking_lot[floor].append(reg_number)
            print(f"✅ Car {reg_number} parked successfully on Floor {floor}")
            return floor

    print("❌ Sorry! The parking lot is completely full.")
    return None


def remove_car(reg_number):
    reg_number = normalize_reg(reg_number)
    if not reg_number:
        print("❌ Registration number cannot be empty!")
        return False

    floor = get_car_floor(reg_number)
    if floor is not None:
        parking_lot[floor].remove(reg_number)
        print(f"✅ Car {reg_number} successfully removed from Floor {floor}")
        return True

    print(f"❌ Car {reg_number} not found in the parking lot!")
    return False


def show_status():
    print("\n" + "=" * 55)
    print("           PARKING LOT STATUS")
    print("=" * 55)

    total_cars = 0
    for floor in range(TOTAL_FLOORS):
        count = len(parking_lot[floor])
        total_cars += count
        cars = ", ".join(parking_lot[floor]) if parking_lot[floor] else "Empty"
        print(f"Floor {floor}: {count}/{MAX_CAPACITY}  |  Cars: {cars}")

    print("-" * 55)
    print(f"Total Cars Parked: {total_cars}/{TOTAL_FLOORS * MAX_CAPACITY}")
    print("=" * 55)


def main_menu():
    while True:
        print("\n" + "=" * 40)
        print("   SMART PARKING LOT SYSTEM")
        print("=" * 40)
        print("1. Park a Car")
        print("2. Remove a Car")
        print("3. Find Car's Floor")
        print("4. Show Parking Status")
        print("5. Exit")
        print("=" * 40)

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            reg = input("Enter car registration number (e.g., KA01AB1234): ")
            park_car(reg)

        elif choice == "2":
            reg = input("Enter car registration number to remove: ")
            remove_car(reg)

        elif choice == "3":
            reg = normalize_reg(input("Enter car registration number: "))
            if not reg:
                print("❌ Registration number cannot be empty!")
            else:
                floor = get_car_floor(reg)
                if floor is not None:
                    print(f"✅ Car {reg} is parked on Floor {floor}")
                else:
                    print(f"❌ Car {reg} is not in the parking lot.")

        elif choice == "4":
            show_status()

        elif choice == "5":
            print("\n👋 Thank you for using Smart Parking System. Goodbye!")
            break

        else:
            print("❌ Invalid choice! Please enter a number between 1 and 5.")


if __name__ == "__main__":
    print("🚗 Welcome to Smart Parking Lot Management System!")
    main_menu()