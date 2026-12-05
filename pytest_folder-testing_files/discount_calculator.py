# Tool 1 : Discount calculator 

def calculate_discount(price, discount): 
    price = float(price)
    discount = float(discount)

    if price <= 0:
        raise ValueError("Price cannot be zero or negative")
    
    if not (0 <= discount <= 100):
        raise ValueError("Discount must below to '100'")
    
    floated_price = price * (1 - discount / 100)
    final_price = round(floated_price, 2)

    return final_price


if __name__ == "__main__":
    try:
        input_price = input("What's the price ")    
        input_discount = input("What's the discount ")
        print(calculate_discount(input_price, input_discount))
    
    except ValueError as e:
        print(f"The program failed: {e}")