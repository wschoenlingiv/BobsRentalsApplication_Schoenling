# -----------------------------------------------------------------
# Assignment Name:  Final Part 2
# Name:             William Schoenling
# -----------------------------------------------------------------

# -----------------------------------------------------------------
# Description
# -----------------------------------------------------------------
This repository contains the application for Bob's Ski & Snowboard 
Rentals. It uses the Part 1 class files created by Mila Weiss.

The application allows users to create rentals, return equipment, view
inventory, and display totals.

# -----------------------------------------------------------------
# Assigned Classes
# -----------------------------------------------------------------
### `RentalEquipment`
Base class for skis and snowboards. Handles rental pricing.

### `Ski`
Represents ski equipment.

### `Snowboard`
Represents snowboard equipment.

### `Customer`
Stores a customer's ID and name.

### `Rental`
Stores rental information and calculates estimates, discounts, and
final bills.

### `RentalShop`
Manages inventory, rentals, returns, and daily totals.

# -----------------------------------------------------------------
# Application Features
# -----------------------------------------------------------------
- Creates new ski and snowboard rentals.
- Checks that enough equipment is available.
- Calculates rental estimates and discounts.
- Stores active rentals until equipment is returned.
- Calculates the final bill using the actual rental length.
- Returns equipment back to inventory.
- Displays current inventory.
- Tracks daily rental totals and revenue.
- Validates user input.

# -----------------------------------------------------------------
# Using the Assigned Classes
# -----------------------------------------------------------------
The original assigned class files were kept unchanged. The application
uses their existing methods for pricing, discounts, inventory, returns,
and daily totals.

My application code handles the menus, user input, active rentals, and
the overall program flow.

# -----------------------------------------------------------------
# Problems and Limitations
# -----------------------------------------------------------------
The assigned classes do not store all active rentals, so the application
uses its own list to keep track of them.

The `Rental` class requires a customer before an estimate can be made.
The application uses a temporary customer for the estimate and creates
the actual customer after the rental is accepted.

# -----------------------------------------------------------------
# Reflection
# -----------------------------------------------------------------
Working with another programmer's code required me to understand their
classes and methods before building the application. I used the existing
class library instead of changing it and added the application code
needed to complete the rental process.

# -----------------------------------------------------------------
# Running the Application
# -----------------------------------------------------------------
Run `bobs_rentals_application.py`.

Enter the starting inventory and use the main menu to create rentals,
process returns, show inventory, or end the day.