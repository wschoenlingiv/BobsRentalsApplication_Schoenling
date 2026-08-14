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
# Display final rental invoice
# -----------------------------------------------------------------
def show_rental_invoice(rental, actual_length):
    subtotal, family_discount, coupon_discount = (
        get_discount_amounts(
            rental,
            actual_length
        )
    )

    final_bill = rental.calculate_final_bill(
        actual_length
    )

    print()
    print("---------------------------------")
    print("Rental Invoice")
    print("---------------------------------")
    print(
        "Customer ID:",
        rental.customer.customer_id
    )
    print(
        "Customer Name:",
        rental.customer.customer_name
    )
    print()
    print("Skis Rented:", rental.ski_quantity)
    print(
        "Snowboards Rented:",
        rental.snowboard_quantity
    )
    print("Rental Period:", rental.rental_period)
    print("Total Rental Time:", actual_length)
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
        "Final Amount Due: ${:.2f}".format(
            final_bill
        )
    )
    print("---------------------------------")

    return final_bill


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

    # Rental must contain at least one item.
    if ski_quantity == 0 and snowboard_quantity == 0:
        print()
        print("A rental must include at least one item.")
        return

    # Make sure enough equipment is available.
    if not rental_shop.check_availability(
        ski_quantity,
        snowboard_quantity
    ):
        print()
        print(
            "The requested equipment is not available."
        )
        print(
            "Skis Available:",
            rental_shop.available_ski_inventory
        )
        print(
            "Snowboards Available:",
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

    # The assigned Rental class requires a customer object.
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

    complete_rental = get_yes_no(
        "Complete this rental? (Y/N): "
    )

    if not complete_rental:
        print()
        print("Rental canceled.")
        return

    print()
    print("---------------------------------")
    print("Customer Information")
    print("---------------------------------")

    customer_id = get_positive_integer(
        "Enter customer ID: "
    )

    # Do not allow the same customer ID to have two.
    for rental_record in active_rentals:
        rental = rental_record["rental"]

        if rental.customer.customer_id == customer_id:
            print()
            print(
                "That customer ID already has "
                "an active rental."
            )
            return

    customer_name = get_customer_name(
        "Enter customer name: "
    )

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
    print("Customer ID:", customer.customer_id)
    print("Customer Name:", customer.customer_name)
    print("Skis Rented:", ski_quantity)
    print("Snowboards Rented:", snowboard_quantity)
    print("Rental Period:", rental_period)
    print("---------------------------------")


# -----------------------------------------------------------------
# Return rented equipment
# -----------------------------------------------------------------
def rental_return(rental_shop, active_rentals):
    print()
    print("---------------------------------")
    print("Rental Return")
    print("---------------------------------")

    if len(active_rentals) == 0:
        print("There are no active rentals.")
        return

    customer_id = get_positive_integer(
        "Enter customer ID: "
    )

    customer_name = get_customer_name(
        "Enter customer name: "
    )

    matching_record = None

    for rental_record in active_rentals:
        rental = rental_record["rental"]

        id_matches = (
            rental.customer.customer_id
            == customer_id
        )

        name_matches = (
            rental.customer.customer_name.lower()
            == customer_name.lower()
        )

        if id_matches and name_matches:
            matching_record = rental_record
            break

    if matching_record is None:
        print()
        print("No matching active rental was found.")
        return

    rental = matching_record["rental"]

    print()
    print("---------------------------------")
    print("Active Rental Found")
    print("---------------------------------")
    print(
        "Customer:",
        rental.customer.customer_name
    )
    print("Skis:", rental.ski_quantity)
    print(
        "Snowboards:",
        rental.snowboard_quantity
    )
    print("Rental Period:", rental.rental_period)
    print("---------------------------------")

    actual_length = get_positive_integer(
        "Enter the actual rental length: "
    )

    final_bill = show_rental_invoice(
        rental,
        actual_length
    )

    rental_shop.return_equipment(
        rental.ski_quantity,
        rental.snowboard_quantity
    )

    rental_shop.add_daily_revenue(
        final_bill
    )

    active_rentals.remove(
        matching_record
    )

    print()
    print("---------------------------------")
    print("Return Completed")
    print("---------------------------------")
    print(
        "Equipment has been returned "
        "to inventory."
    )
    print(
        "Amount Collected: ${:.2f}".format(
            final_bill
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