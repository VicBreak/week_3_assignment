# Calculating Discount
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        return price * (1 - discount_percent / 100)
    else:
        return price
    
# Example usage
price = int(input("Enter the price of the item: "))
discount_percent = int(input("Enter the discount percentage: "))
final_price = calculate_discount(price, discount_percent)
print(f"The final price after discount is: {final_price}")