bread_price = 15
quantity = 6

total_price = bread_price * quantity

money = 100

print("Total price:", total_price)

can_pay = money >= total_price
print("Can pay:", can_pay)
Exercise 2 — Mobile Internet Recharge
balance = 1200
recharge_price = 1000

remaining_balance = balance - recharge_price

print("Remaining balance:", remaining_balance)

enough_money = remaining_balance > 100
print("More than 100 DA left:", enough_money)
Exercise 3 — University Grades
math = 14
python_grade = 16
database = 12

average = (math + python_grade + database) / 3

print("Average:", average)

passed = average >= 10
print("Passed:", passed)
Exercise 4 — Fuel Cost for a Trip
distance = 55
consumption = 7      # liters per 100 km
fuel_price = 45      # DA per liter

liters_used = (distance * consumption) / 100

total_cost = liters_used * fuel_price

print("Liters used:", liters_used)
print("Total cost:", total_cost)

cheap_trip = total_cost < 200
print("Cost less than 200 DA:", cheap_trip)
Exercise 5 — Graduation Announcement
first_name = "Yasser"
university = "USTHB"
year = "2026"

message = (
    "Hello, my name is " + first_name +
    ". I graduated from " + university +
    " in " + year + "."
)

print(message)

print("Length:", len(message))

print("Contains 'graduated':", "graduated" in message)

print(message.upper())
Exercise 6 — Debugging Variables, Arithmetic, and Comparisons
Corrected Version
price = 250
notebook_price = 120

total = price + notebook_price

money = 500

can_buy = money >= total

print(total)
print(can_buy)
Output
370
True
Errors Found
1price → variable names cannot start with a number.
notebook-price → - is interpreted as subtraction.
=> → Python uses >=.
Exercise 7 — Debugging Strings
Corrected Version
city = "Alger"

print(city[2])

print(city.upper())

print(city + " 2026")

print(city[0:20])

print(city.lower())



Index 10 does not exist.

Error 2
print(city.upper)

This prints the method itself instead of calling it.

Correct:

print(city.upper())
Error 3
print(city + 2026)

Cannot concatenate a string and an integer.

Correct:

print(city + " 2026")

or

print(city + str(2026))
Why does this not crash?
print(city[0:20])

Python slices are safe. If the end index is larger than the string length, Python simply returns all available characters.

Result:

Blida
Bonus Solution
print(city[-1])
print(city[-10])

Output:

a
IndexError

Explanation:

B l i d a
0 1 2 3 4

a d i l B
-1-2-3-4-5
city[-1] means the last character → works.
city[-10] is outside the valid range → raises an IndexError.

After completing these 7 exercises, a beginner should be comfortable with:

Variables
Naming rules
Arithmetic operations
Comparisons
Boolean values
Strings
String methods
String indexing
String slicing
Common Python errors and debugging techniques