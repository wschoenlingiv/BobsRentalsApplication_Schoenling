# -----------------------------------------------------------------
# Assignment Name:  Final Part 2
# Name:             William Schoenling
# -----------------------------------------------------------------

from customer import Customer
from rental import Rental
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
# Get a whole number greater than zero
# -----------------------------------------------------------------
def get_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt))

            if value <= 0:
                print("Please enter a whole number greater than zero.")
            else:
                return value

        except ValueError:
            print("Please enter a valid whole number.")


# -----------------------------------------------------------------
# Get rental period
# -----------------------------------------------------------------
def get_rental_period():
    while True:
        print()
        print("---------------------------------")
        print("Rental Period")
        print("---------------------------------")
        print("1. Hourly")
        print("2. Daily")
        print("3. Weekly")
        print("---------------------------------")

        choice = input("Enter your selection: ").strip()

        if choice == "1":
            return "Hourly"
        elif choice == "2":
            return "Daily"
        elif choice == "3":
            return "Weekly"
        else:
            print("Please enter a number from 1 through 3.")


# -----------------------------------------------------------------
# Get a yes or no response
# -----------------------------------------------------------------
def get_yes_no(prompt):
    while True:
        response = input(prompt).strip().upper()

        if response == "Y":
            return True
        elif response == "N":
            return False
        else:
            print("Please enter Y or N.")


# -----------------------------------------------------------------
# Get a customer name
# -----------------------------------------------------------------
def get_customer_name(prompt):
    while True:
        customer_name = input(prompt).strip()

        if customer_name == "":
            print("Customer name cannot be blank.")
        else:
            return customer_name


# -----------------------------------------------------------------
# Display current inventory
# -----------------------------------------------------------------
def show_inventory(rental_shop):
    print()
    print("---------------------------------")
    print("Current Inventory")
    print("---------------------------------")
    print("Skis Available:",
          rental_shop.available_ski_inventory)
    print("Snowboards Available:",
          rental_shop.available_snowboard_inventory)
    print("---------------------------------")


# -----------------------------------------------------------------
# Display end-of-day totals
# -----------------------------------------------------------------
def show_end_of_day(rental_shop):
    print()
    print("---------------------------------")
    print("End of Day")
    print("---------------------------------")
    print("Total Skis Rented:",
          rental_shop.daily_skis_rented)
    print("Total Snowboards Rented:",
          rental_shop.daily_snowboards_rented)
    print(
        "Total Daily Revenue: ${:.2f}".format(
            rental_shop.daily_revenue
        )
    )
    print("---------------------------------")


# -----------------------------------------------------------------
# Calculate discount amounts
# -----------------------------------------------------------------
def get_discount_amounts(rental, rental_length):
    subtotal = rental.calculate_subtotal(rental_length)

    after_family_discount = rental.apply_family_discount(
        subtotal
    )

    family_discount = (
        subtotal - after_family_discount
    )

    after_coupon_discount = rental.apply_coupon_discount(
        after_family_discount
    )

    coupon_discount = (
        after_family_discount - after_coupon_discount
    )

    return (
        subtotal,
        family_discount,
        coupon_discount
    )


# -----------------------------------------------------------------
# Display rental estimate
# -----------------------------------------------------------------
def show_rental_estimate(rental, estimated_length):
    subtotal, family_discount, coupon_discount = (
        get_discount_amounts(
            rental,
            estimated_length
        )
    )

    final_price = rental.calculate_estimate(
        estimated_length
    )

    print()
    print("---------------------------------")
    print("Rental Estimate")
    print("---------------------------------")
    print("Skis:", rental.ski_quantity)
    print("Snowboards:", rental.snowboard_quantity)
    print("Rental Period:", rental.rental_period)
    print("Estimated Rental Length:", estimated_length)
    print()
    print(
        "Price Before Discounts: ${:.2f}".format(
            subtotal
        )
    )
    print(
        "Family Discount: -${:.2f}".format(
            family_discount
        )
    )
    print(
        "Coupon Discount: -${:.2f}".format(
            coupon_discount
        )
    )
    print(
        "Estimated Final Price: ${:.2f}".format(
            final_price
        )
    )
    print("---------------------------------")


# -----------------------------------------------------------------
# Main Program
# -----------------------------------------------------------------
def main():
    print("---------------------------------")
    print("Bob's Ski & Snowboard Rentals")
    print("---------------------------------")
    print()

    ski_inventory = get_nonnegative_integer(
        "Enter the starting number of skis: "
    )

    snowboard_inventory = get_nonnegative_integer(
        "Enter the starting number of snowboards: "
    )

    rental_shop = RentalShop(
        ski_inventory,
        snowboard_inventory
    )

    active_rentals = []

    while True:
        print()
        print("---------------------------------")
        print("Main Menu")
        print("---------------------------------")
        print("1. New Customer Rental")
        print("2. Rental Return")
        print("3. Show Inventory")
        print("4. End of Day")
        print("---------------------------------")

        choice = input(
            "Enter your selection: "
        ).strip()

        if choice == "1":
            new_customer_rental(
                rental_shop,
                active_rentals
            )

        elif choice == "2":
            rental_return(
                rental_shop,
                active_rentals
            )

        elif choice == "3":
            show_inventory(
                rental_shop
            )

        elif choice == "4":
            show_end_of_day(
                rental_shop
            )

            print(
                "Bob's Ski & Snowboard Rentals "
                "is now closed."
            )

            break

        else:
            print(
                "Please enter a number "
                "from 1 through 4."
            )


if __name__ == "__main__":
    main()