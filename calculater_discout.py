def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    
    Args:
        price (float): The original price of the item
        discount_percent (float): The discount percentage
    
    Returns:
        float: The final price after discount (if discount >= 20%) or original price
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# Main program
def main():
    try:
        # Get user input
        price = float(input("Enter the original price of the item: $"))
        discount_percent = float(input("Enter the discount percentage: "))
        
        # Validate inputs
        if price < 0:
            print("Error: Price cannot be negative.")
            return
        if discount_percent < 0:
            print("Error: Discount percentage cannot be negative.")
            return
        
        # Calculate the final price
        final_price = calculate_discount(price, discount_percent)
        
        # Display results
        if discount_percent >= 20:
            savings = price - final_price
            print(f"\nDiscount applied: {discount_percent}%")
            print(f"Original price: ${price:.2f}")
            print(4f"Discount amount: ${savings:.2f}")
            print(f"Final price: ${final_price:.2f}")
        else:
            print(f"\nNo discount applied (discount must be 20% or higher)")
            print(f"Final price: ${final_price:.2f}")
    
    except ValueError:
        print("Error: Please enter valid numbers for price and discount percentage.")

# Run the program
if __name__ == "__main__":
    main()