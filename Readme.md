# Interactive Smart Parking Lot System

A command-line parking lot management tool built in Python. It tracks vehicles across multiple floors, automatically assigns spots on the lowest available floor, validates registration numbers, and displays real-time occupancy status.

## Features

- **Lowest-Floor Assignment:** Automatically parks incoming vehicles on the lowest floor with an open slot.
- **Duplicate & Empty-Input Protection:** Normalizes registration numbers (trimming whitespace and converting to uppercase) before every operation to prevent duplicate entries and invalid blanks.
- **Zero-Safe Floor Lookup:** Properly distinguishes Floor `0` from "not found" using explicit `is not None` checks.
- **Dynamic Configuration:** Builds the parking lot dictionary directly from `TOTAL_FLOORS`, so changing the floor count never triggers a `KeyError`.
- **Live Occupancy Overview:** Displays per-floor car counts, parked registration numbers, and total lot capacity.
- **Zero External Dependencies:** Runs entirely on Python's standard library.

## Configuration

Update the constants at the top of `parking_lot.py` to resize the parking lot:

```python
TOTAL_FLOORS = 4   # Floors indexed from 0 to TOTAL_FLOORS - 1
MAX_CAPACITY = 5   # Maximum vehicles per floor (20 total by default)
```

## Getting Started

1. Make sure **Python 3.6+** is installed (required for f-strings).
2. Save the script as `parking_lot.py` inside your project folder.
3. Run the program from your terminal (or VS Code integrated terminal):

```bash
python parking_lot.py
```

*(On systems where `python` points to Python 2 or is unavailable, use `python3 parking_lot.py`.)*

## Menu Options

| Option | Action | Function Used |
| --- | --- | --- |
| `1` | Park a car on the lowest available floor | `park_car(reg_number)` |
| `2` | Remove a parked car by registration number | `remove_car(reg_number)` |
| `3` | Find which floor a specific car is parked on | `get_car_floor(reg_number)` |
| `4` | Display occupancy status across all floors | `show_status()` |
| `5` | Exit the application | Breaks `main_menu()` loop |

## Sample Usage

```text
🚗 Welcome to Smart Parking Lot Management System!

========================================
   SMART PARKING LOT SYSTEM
========================================
1. Park a Car
2. Remove a Car
3. Find Car's Floor
4. Show Parking Status
5. Exit
========================================

Enter your choice (1-5): 1
Enter car registration number (e.g., KA01AB1234): ka01ab1234
✅ Car KA01AB1234 parked successfully on Floor 0

Enter your choice (1-5): 4

=======================================================
           PARKING LOT STATUS
=======================================================
Floor 0: 1/5  |  Cars: KA01AB1234
Floor 1: 0/5  |  Cars: Empty
Floor 2: 0/5  |  Cars: Empty
Floor 3: 0/5  |  Cars: Empty
-------------------------------------------------------
Total Cars Parked: 1/20
=======================================================
```

## Code Structure

- `normalize_reg(reg_number)` — Standardizes registration input by removing leading/trailing spaces and uppercasing characters (safely handling non-string values).
- `get_car_floor(reg_number)` — Searches floors sequentially and returns the floor index, or `None` if not found.
- `park_car(reg_number)` — Validates input, blocks duplicate registrations, and parks the car on the lowest available floor.
- `remove_car(reg_number)` — Validates input, locates the car via `get_car_floor()`, and removes it from that floor.
- `show_status()` — Prints per-floor listings and overall capacity usage.
- `main_menu()` — Runs the interactive CLI loop and routes user selections.

## Key Takeaways from Building This

- Generating dictionaries dynamically with comprehensions (`{floor: [] for floor in range(TOTAL_FLOORS)}`) instead of hardcoding keys.
- Centralizing input validation inside core functions rather than trusting menu-level checks alone.
- Reusing helper functions (`get_car_floor()`) to avoid duplicated search loops.
- Checking `if floor is not None:` so a valid index of `0` is never mistaken for `False`.

## Planned Improvements

- Refactor global state into a `ParkingLot` class using Object-Oriented Programming.
- Add a secondary `dict` mapping registration numbers to floors for average $O(1)$ lookup if scaled beyond small lots.
- Persist parked vehicle records to a JSON file so data survives restarts.
- Track entry timestamps and calculate duration-based parking fees.
