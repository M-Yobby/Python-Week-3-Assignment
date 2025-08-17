# Function to calculate the final price after discount
def calculate_discount(price, discount_percent):
    """
    This function calculates the final price of an item.
    If the discount percentage is 20% or higher, it applies the discount.
    Otherwise, it returns the original price.
    """
    if discount_percent >= 20:  # check if discount is 20% or more
        discount_amount = price * (discount_percent / 100)  # calculate how much to subtract
        final_price = price - discount_amount  # apply discount
        return final_price
    else:
        return price  # return original price if discount is less than 20%


# --- Main Program ---

# Ask user to enter the original price
price = float(input("Enter the original price of the item: "))

# Ask user to enter the discount percentage
discount_percent = float(input("Enter the discount percentage: "))

# Call the function to calculate the final price
final_price = calculate_discount(price, discount_percent)

# Display results
if discount_percent >= 20:
    print(f"The final price after {discount_percent}% discount is: {final_price} Ksh")
else:
    print(f"No discount applied. The price remains: {final_price} Ksh")
