# Bob's Ski & Snowboard Rentals

**Name:** Mila Weiss  
**Course:** CPDM-120 Object-Oriented Programming  
**Project:** Final Project Part 1  

## Project Description

This project is a reusable Python class library for Bob's Ski & Snowboard Rentals.

The library provides classes for customers, rental equipment, rental pricing, discounts, inventory tracking, returns, and daily totals.

This is Part 1 of the project, so it does not include a menu system or a complete rental application.

## Classes

### RentalEquipment

`RentalEquipment` is the parent class for rental equipment.

It stores the hourly, daily, and weekly rental rates and provides a method for calculating the best available rental price.

Important properties:

- `hourly_rate`
- `daily_rate`
- `weekly_rate`

Important method:

- `calculate_best_price(rental_period, rental_length)`

### Ski

`Ski` is a child class of `RentalEquipment`.

It uses the following rental rates:

- Hourly: $15
- Daily: $50
- Weekly: $200

It inherits the rental-rate properties and best-price calculation from `RentalEquipment`.

### Snowboard

`Snowboard` is a child class of `RentalEquipment`.

It uses the following rental rates:

- Hourly: $10
- Daily: $40
- Weekly: $160

It inherits the rental-rate properties and best-price calculation from `RentalEquipment`.

### Customer

`Customer` stores the information for the person paying for the rental.

Important properties:

- `customer_id`
- `customer_name`

The property setters validate that the customer ID is greater than zero and that the customer name is not blank.

### Rental

`Rental` represents one customer rental.

It stores the customer, ski quantity, snowboard quantity, rental period, and coupon code.

Important properties:

- `customer`
- `ski_quantity`
- `snowboard_quantity`
- `rental_period`
- `coupon_code`

Important methods:

- `get_total_items()`
- `calculate_subtotal(rental_length)`
- `apply_family_discount(rental_cost)`
- `apply_coupon_discount(rental_cost)`
- `calculate_total(rental_length)`
- `calculate_estimate(estimated_length)`
- `calculate_final_bill(actual_length)`

A rental containing three through five items receives a 25% family discount.

A coupon code ending in `BBP` receives a 10% discount.

When both discounts apply, the family discount is applied first, followed by the coupon discount.

### RentalShop

`RentalShop` stores and manages the ski and snowboard inventory.

It also tracks the number of items rented and the total rental revenue collected during the day.

Important properties:

- `starting_ski_inventory`
- `starting_snowboard_inventory`
- `available_ski_inventory`
- `available_snowboard_inventory`
- `daily_skis_rented`
- `daily_snowboards_rented`
- `daily_revenue`

Important methods:

- `check_availability(ski_quantity, snowboard_quantity)`
- `rent_equipment(ski_quantity, snowboard_quantity)`
- `return_equipment(ski_quantity, snowboard_quantity)`
- `add_daily_revenue(rental_revenue)`

## Object-Oriented Programming Concepts

### Encapsulation

Encapsulation is demonstrated through private attributes, properties, and property setters.

For example, customer information, rental quantities, rental rates, and inventory values are stored in private attributes and validated before they are changed.

### Inheritance

`Ski` and `Snowboard` inherit from the `RentalEquipment` parent class.

This allows both child classes to reuse the rental-rate properties and best-price method.

### Polymorphism

Polymorphism is demonstrated when the same `calculate_best_price()` method is called on both `Ski` and `Snowboard` objects.

The method produces different results because each child class has different rental rates.

### Abstraction

The classes hide the internal details of pricing, discounts, and inventory calculations.

An application programmer can call methods such as `calculate_estimate()`, `calculate_final_bill()`, or `rent_equipment()` without needing to know every calculation performed inside the method.

## Testing

The `test_bobs_rentals.py` file contains a `main()` function that tests:

- Customer properties
- Ski and snowboard rental rates
- Best-price calculations
- Inheritance and polymorphism
- Family and coupon discounts
- Estimated and final rental costs
- Inventory availability
- Renting and returning equipment
- Daily rental totals
- Daily revenue

## Running the Testing File

1. Open the repository folder in Visual Studio or another Python editor.
2. Open `test_bobs_rentals.py`.
3. Set `test_bobs_rentals.py` as the startup file if necessary.
4. Run the file.

No menu or user input is required because this file only tests the classes and methods created for Part 1.