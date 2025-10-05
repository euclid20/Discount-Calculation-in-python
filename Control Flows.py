def calculate_discount(price, discount_percent):
    # 1. Check if the discount is 20% or higher
    if discount_percent >= 20:
        # Calculate the discount amount
        discount_amount = price * (discount_percent / 100)
        
        # Calculate the final price
        final_price = price - discount_amount
        
        return final_price
    else:
        # If the discount is less than 20%, return the original price
        return price
# --- Main Program Logic ---

# 2. Prompt the user for input
try:
    original_price = float(input("Enter the original price of the item: "))
    discount_percentage = float(input("Enter the discount percentage (e.g., 25 for 25%): "))
    
    # Calculate the final price using the function
    final_price = calculate_discount(original_price, discount_percentage)
    
    # Determine if a discount was applied for the output message
    if final_price < original_price:
        print(f"\nA discount of {discount_percentage}% was applied.")
        print(f"The final price after discount is: ${final_price:.2f}")
    else:
        print("\nNo discount was applied because the percentage was less than 20%.")
        print(f"The original price is: ${original_price:.2f}")

except ValueError:
    print("Invalid input. Please ensure you enter valid numbers for price and percentage.")