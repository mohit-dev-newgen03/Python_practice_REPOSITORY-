# Tool 2 : User's registration, handle validator system

def format_handle(raw_handle):
    if not isinstance(raw_handle, str):
        raise TypeError("Handle must be a string") 

    raw_handle = raw_handle.strip().lower()

    if " " in raw_handle:
        raise ValueError("Handle cannot contain spaces")

    if not raw_handle.startswith("@"):
        raw_handle = "@" + raw_handle

    if len(raw_handle) < 4 or len(raw_handle) > 16:
        raise ValueError("Invalid handle length")

    return raw_handle


if __name__ == "__main__":
    try:
        user_input = input("Please provide your handle name ")    
        print(format_handle(user_input))
    except (TypeError, ValueError) as e:
        print(f"Invalid input: {e}")