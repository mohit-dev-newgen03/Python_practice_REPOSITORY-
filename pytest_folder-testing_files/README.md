# Pytest folder, for files that use pytest.

Hello everyone, in this folder I've stored every files and programs that uses a another file to test there codes through pytest,
so as you read this folder's readme, You'll find some links of that codebases and testing files.


# Tool 1 : Discount calculator
### [here's the Discount calculator](discount_calculator.py)
#### [here's the test file](test_discount_calculator.py)

This is my first tool inside the `pytest` folder. It calculates a discount by taking the price and discount percentage as input from the user.

The discount must be between 0 and 100. It cannot exceed 100. If it does, the code raises an error. In the normal Python file, we handle this error using a `try-except` block and show the user a warning message without letting the program crash.

We also validate the price to make sure it is neither negative nor zero. If the user enters an invalid price, the code raises a `ValueError`. Any `ValueError` caused by invalid user input is handled inside the `try-except` block in the main file.

However, in the `pytest` file, we catch the `ValueError` directly using pytest so that we can test whether the expected error is raised or not. In the main file, we handle it using `try-except`, while in the test file, we test it directly.

After writing the tests, I tested the code using different functions and separate test sections. I also covered different edge cases to make sure the tool works correctly under different conditions.


# Tool 2 : User's registration, handle validator system
### [here's the User's registration, handle validator system](handle.py)
#### [here's the test file](test_handle.py)

I built this new tool to validate social media handles for platforms like Instagram, X (formerly Twitter), and LinkedIn.

The tool takes a user's handle as input and checks whether it follows the required rules. It rejects handles that are too short, too long, or contain spaces. The handle must be more than 4 characters and less than 16 characters long. It also checks whether the handle starts with an `@` symbol. If the `@` symbol is missing, the code will add it at the starting`.

I used two `ValueError` exceptions and one `TypeError` to handle different types of invalid input. Whenever the user enters something incorrectly, the tool displays a clear error message explaining the problem.

I followed the same approach as in my previous project: the main file handles errors and displays their messages, while the pytest file directly checks those errors to make sure they are raised when expected.

Overall, this was a simple tool built mainly to practise writing tests with `pytest` and understand its syntax.