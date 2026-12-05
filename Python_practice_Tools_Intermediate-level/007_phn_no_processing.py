# 7 Tool : Indian Phone no. processing system

def phone_numbers_processing(phone_number):
    allowed_digits = "0123456789"
    valid_first_digits = ("6", "7", "8", "9")
    digits_only = ""

    for char in phone_number:
        if char in allowed_digits:
            digits_only += char

    if len(digits_only) == 12 and digits_only.startswith("91"):
        digits_only = digits_only[-10:]

    if len(digits_only) == 10 and digits_only.startswith(valid_first_digits):
        return digits_only

    return None

users_input = input("Please give us your phone Number")
result = phone_numbers_processing(users_input)

if result is None:
    print("Please provide a valid Indian mobile number.")
else:
    print(result)