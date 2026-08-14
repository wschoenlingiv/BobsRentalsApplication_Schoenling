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
def get_positive_integer(prompt):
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
# Get rental period
# -----------------------------------------------------------------
def get_rental_period():
    while True:
        print()
        print("Rental Period")
        print("1. Hourly")
        print("2. Daily")
        print("3. Weekly")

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



# -----------------------------------------------------------------
# Display rental estimate
# -----------------------------------------------------------------
def show_rental_estimate(rental, estimated_length):
    subtotal = rental.calculate_subtotal(estimated_length)

    after_family_discount = rental.apply_family_discount(subtotal)
    family_discount = subtotal - after_family_discount

    after_coupon_discount = rental.apply_coupon_discount(
        after_family_discount
    )
    coupon_discount = (
        after_family_discount - after_coupon_discount
    )

    final_price = rental.calculate_estimate(estimated_length)

    print()
    print("---------------------------------")
    print("Rental Estimate")
    print("---------------------------------")
    print("Skis:", rental.ski_quantity)
    print("Snowboards:", rental.snowboard_quantity)
    print("Rental Period:", rental.rental_period)
    print("Estimated Rental Length:", estimated_length)
    print()
    print("Price Before Discounts: ${:.2f}".format(subtotal))

    if family_discount > 0:
        print(
            "Family Discount: -${:.2f}".format(
                family_discount
            )
        )
    else:
        print("Family Discount: $0.00")

    if coupon_discount > 0:
        print(
            "Coupon Discount: -${:.2f}".format(
                coupon_discount
            )
        )
    else:
        print("Coupon Discount: $0.00")

    print(
        "Estimated Final Price: ${:.2f}".format(
            final_price
        )
    )
    print("---------------------------------")



# -----------------------------------------------------------------
# Create a new customer rental
# -----------------------------------------------------------------
def new_customer_rental(rental_shop, active_rentals):
    print()
    print("---------------------------------")
    print("New Customer Rental")
    print("---------------------------------")

    ski_quantity = get_nonnegative_integer(
        "Enter the number of skis requested: "
    )

    snowboard_quantity = get_nonnegative_integer(
        "Enter the number of snowboards requested: "
    )

    # A rental must include at least one item
    if ski_quantity == 0 and snowboard_quantity == 0:
        print("A rental must include at least one item.")
        return

    # Check available inventory
    if not rental_shop.check_availability(
        ski_quantity,
        snowboard_quantity
    ):
        print()
        print("The requested equipment is not available.")
        print(
            "Skis available:",
            rental_shop.available_ski_inventory
        )
        print(
            "Snowboards available:",
            rental_shop.available_snowboard_inventory
        )
        return

    rental_period = get_rental_period()

    estimated_length = get_positive_integer(
        "Enter the estimated rental length: "
    )

    coupon_code = input(
        "Enter coupon code or press Enter for none: "
    ).strip().upper()

    # Temporary customer is needed because Mila's Rental
    # requires a customer before an estimate can be calculated.
    temporary_customer = Customer(
        1,
        "Estimate Customer"
    )

    estimate_rental = Rental(
        temporary_customer,
        ski_quantity,
        snowboard_quantity,
        rental_period,
        coupon_code
    )

    show_rental_estimate(
        estimate_rental,
        estimated_length
    )

    if not get_yes_no(
        "Would the customer like to complete the rental? (Y/N): "
    ):
        print("Rental canceled.")
        return

    print()
    print("---------------------------------")
    print("Customer Information")
    print("---------------------------------")

    customer_id = get_positive_integer(
        "Enter customer ID: "
    )

    # Prevent duplicate active customer IDs
    for rental_record in active_rentals:
        if (
            rental_record["rental"].customer.customer_id
            == customer_id
        ):
            print(
                "That customer ID already has an active rental."
            )
            return

    while True:
        customer_name = input(
            "Enter customer name: "
        ).strip()

        if customer_name == "":
            print("Customer name cannot be blank.")
        else:
            break

    customer = Customer(
        customer_id,
        customer_name
    )

    rental = Rental(
        customer,
        ski_quantity,
        snowboard_quantity,
        rental_period,
        coupon_code
    )

    rental_shop.rent_equipment(
        ski_quantity,
        snowboard_quantity
    )

    active_rentals.append({
        "rental": rental,
        "estimated_length": estimated_length
    })

    print()
    print("---------------------------------")
    print("Rental Completed")
    print("---------------------------------")
    print("Customer:", customer.customer_name)
    print("Customer ID:", customer.customer_id)
    print("Skis Rented:", ski_quantity)
    print("Snowboards Rented:", snowboard_quantity)
    print("Rental Period:", rental_period)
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

        choice = input("Enter your selection: ").strip()

        if choice == "1":
            print()
            print("New Customer Rental is not implemented yet.")

        elif choice == "2":
            print()
            print("Rental Return is not implemented yet.")

        elif choice == "3":
            show_inventory(rental_shop)

        elif choice == "4":
            show_end_of_day(rental_shop)
            print("Bob's Ski & Snowboard Rentals is now closed.")
            break

        else:
            print("Please enter a number from 1 through 4.")


if __name__ == "__main__":
    main()