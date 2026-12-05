**History of all the tools that I'll build along learning python**

Hey, everyone, this is the README file for all the Tool I'll build in this folder.


### [1st Tool :- File approval system according to extension and size.](001_file_approval_system.py)

I didn't have to put in much effort to build this tool. I was able to create it quite easily using some of my previous practice, along with a few built-in functions and string methods.

My main goal was to practise what I had learned in the previous lectures, so I used a combination of expressions and methods to build this tool.

These are all just basic fundamentals, and I used them to create this small tool while practising what I had learned.


### [2 Tool :- Taxi charges calculator](002_taxi_charges_calculator.py)

Before building this small taxi fare calculator, I had created a similar tool for calculating e-commerce purchase bills. However, in that project, I used `return` statements almost everywhere, which made the code look quite messy and cluttered. So, I decided not to include that project here.

Instead, I shared my code with AI through Google AI Labs, got feedback and guidance, and then specifically asked it to teach me how to write cleaner code.

After some more practice and careful thinking, I wrote this new taxi fare calculator. Although you'll still notice several beginner-level aspects in the code, I gave it my best effort, and I'll keep improving as I learn more.

**About This Tool:**

This tool calculates taxi fares in USD. It includes:

- Night charges.
- Booking fees.
- Discounts on every 5th ride (5th, 10th, 15th, and so on).


### [3rd Tool :- Shoping cart calculator using list](003_shoppingcart_calculator.py)

I built this tool to calculate the total of a shopping cart. It takes a list of item prices from the user as input, removes invalid prices such as negative and zero values, and then calculates the total cost along with the number of valid items added to the cart.

While building this tool, I faced a few challenges.

The first issue was that values received through `input()` are strings, not lists. So, I initially thought about how to convert that input into a list. I took a wrong approach at first, but based on my understanding at the time, it seemed like the right thing to do.

I wrapped the input in parentheses and added `list` before it, thinking that would solve the problem. However, I got an error.

Instead of giving up, I looked more closely at the error and tried to understand what was going wrong. After some research, I found that `ast.literal_eval()` could help me convert the input into a Python list.

But I made another mistake: I used the method without importing `ast`, so it wasn't working. After thinking about it a little more, I finally figured out the issue and solved it!

There is still one limitation: the user has to enter the prices inside square brackets (`[]`), otherwise `ast.literal_eval()` may fail. However, the core logic works correctly.

As I learn more functions like `map()` and other built-in methods, I'll try to improve this tool further.

**Also, this is my first task involving Python lists, so it was a good learning experience for me!**


### [4th Tool :- Expense tracker (total, hgihest, and average expenses)](004_expense_tracker.py)

This tool took me a little more time to build. I created an Expense Tracker that takes expenses from the user one by one and stops when the user types `done`.

It stores all the expenses in a list and calculates the total amount spent, saving it in a variable called `total_expenses`.

After that, it finds the highest expense and stores it in `highest_expense`. Finally, it calculates the average expense and stores it in another variable.

At first, I got a little stuck trying to figure out how to find the highest value from the list. I initially thought about creating a loop and using conditionals to solve this.

However, while testing my code and searching for a solution on Google, I discovered that Python has a built-in function called `max()` that can do this much more easily.

So, I used `max()` and finally managed to complete the tool!

It was another good learning experience, and I'm gradually getting more comfortable with Python lists, loops, conditionals, and built-in functions.


### [Tool 5 : Printig user's favourite singers top 3 song and there tracks](005_singers_top3_songs.py)

In this code that I wrote, titled “Tool 5: Printing the user's favourite singers' top 3 songs and their tracks,” I spent the most time today, 25/11/2026.

The reason was that I searched a lot of things to complete it, and I used things in it that were a first for me. I called the API and used the data that came from it to print the output. Along with that, I also checked validation—whether the data coming from the API is empty, whether the website is down, or whether the user has given the wrong name—so I tested these kinds of edge cases here.

In this, I saw bugs multiple times and solved them. Once it started returning None, but I saw that the reason was that I hadn’t used return in the function at all. Then once, the same loop kept returning the same name and album again and again—the output kept coming repeatedly—but the reason was that I had initialized the dict outside the loop. But then, in the end, I fixed everything slowly, and finally I fixed it, and I got the output I wanted.


### [Tool 6 : Currency converter against USD](006_currency_converter.py)

In this tool, I made a currency converter. In this, I also kept edge cases in mind. Although this is my learning phase, 
so AI is helping me fully in this, but I keep getting to learn new things, 
such as making the code small and clean and readable, then making the code efficient, 
avoiding too much deep and nested use, and along with that staying safe from error clauses and keeping an eye on them, 
and thinking of as many edge cases as possible and handling them well in advance, and informing the user about them. 

In making this tool too, I learned this same thing, and it was just a small usable tool that calculates the total amount of any currency anywhere in exchange for USD by taking USD input from you.


### [7 Tool : Indian Phone no. processing system](007_phn_no_processing.py)

In this Python code, I created a number processing unit that takes a phone number as input from the user. The phone number is received as a string, and we process it to extract only the digits.

If the user enters text instead of a phone number, adds hyphens, or uses any other special characters, the code removes all of them and keeps only the digits. These digits are then stored in a string called `digits_only`.

Next, we check its length. If the length is neither 10 nor 12 digits, the function automatically returns `None`. The result is then checked using an `if-else` condition. If it is `None`, the user is asked to provide a valid Indian mobile number.

If the length is 12, we use `startswith()` to check whether the number begins with `91`. If both conditions are true, we remove the starting `91` and extract the last 10 digits using string slicing with `[-10:]`.

After that, we check whether the number starts with one of the valid first digits: 6, 7, 8, or 9. We also make sure that all the digits belong to the allowed range.

This was my first time using `startswith()` and string slicing together. I also worked with two separate conditions: one for 12-digit numbers and another for 10-digit numbers. If neither condition is satisfied, the function returns `None`.