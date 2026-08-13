# -----------------------------------------------------------------
# Assignment Name:  Final Part 2
# Name:             William Schoenling
# -----------------------------------------------------------------

from rental_shop import RentalShop


# -----------------------------------------------------------------
# Get a whole number that is zero or greater
# -----------------------------------------------------------------
def get_nonnegative_integer(prompt):
    while True:
        try:
            value = int(input(prompt))

            if value < 0:
                print("Please enter a whole number of zero or greater.")
            else:
                return value

        except ValueError:
            print("Please enter a valid whole number.")


# -----------------------------------------------------------------
# Display current inventory
# -----------------------------------------------------------------
def show_inventory(rental_shop):
    print()
    print("---------------------------------")
    print("Current Inventory")
    print("---------------------------------")
    print("Skis Available:", rental_shop.available_ski_inventory)
    print("Snowboards Available:", rental_shop.available_snowboard_inventory)
    print("---------------------------------")
    print()


# -----------------------------------------------------------------
# Display end-of-day totals
# -----------------------------------------------------------------
def show_end_of_day(rental_shop):
    print()
    print("---------------------------------")
    print("End of Day")
    print("---------------------------------")
    print("Total Skis Rented:", rental_shop.daily_skis_rented)
    print("Total Snowboards Rented:", rental_shop.daily_snowboards_rented)
    print("Total Daily Revenue: ${:.2f}".format(rental_shop.daily_revenue))
    print("---------------------------------")
    print()