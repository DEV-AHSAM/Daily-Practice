from functools import wraps
from queue import PriorityQueue


# def conditional_practice():
#     a = int(input("Enter the value for a: "))
#     b = int(input("Enter the value for b: "))
#     if (a*b)<= 1000:
#         print("The result is: " ,a*b)
#     else:
#         print("The result is: " ,a+b)

# conditional_practice()

# def range_sum():
#     range_input = int(input("Enter the range: "))
#     previous_number =0
#     for current_number in range(range_input):
#         total = current_number+ previous_number
#         print('Current number: ',current_number, 'previous_number: ',previous_number, 'sum: ', total)
#         previous_number = current_number
#
# range_sum()


# def print_even_index():
#     input_string = str(input("Enter a string: "))
#     count =0
#     for i in range(len(input_string)):
#         if i%2 != 0:
#             print("Odd index: ",i,"Character ",input_string[i] , "\n")
#             count+=1
#     print("The count is ",count)
#
#
# print_even_index()


# def slice_string():
#     input_string = str(input("Enter the String: "))
#     start = int(input("Enter the Start Index: "))
#     x = input_string[start:]
#     print("Removed Characters after the interval:",start, "is:", x)
#
# slice_string()

# def check_first_last():
#     list1 = list(input("Please enter a list: "))
#     print(list1)
#     # list1=list(list_input.split())
#     first = list1[0]
#     last = list1[-1]
#     if first == last:
#         print("Equal BRO")
#     else:
#         print("RIP BRO")
#
# check_first_last()

# def list_divisible():
#     list_input = input("Enter a list: ")
#     list1 = [int(num) for num in list_input.split()]
#     for i in list1:
#         if i % 5 == 0:
#             print(i)
#
# list_divisible()


# def leap_year(year):
#     if year %4 ==0 and year % 100 !=0 or year % 400 == 0:
#         print("leap year")
#     else:
#         print("not a leap year")
#
# leap_year(2020)
# leap_year(2022)
# leap_year(2021)
# leap_year(2023)
# leap_year(2024)


# def weather_teller():
#     weather_input =  int(input("Enter the temperature :-- "))
#     if weather_input < 0:
#         print("Freezing Cold")
#     elif 0 <= weather_input < 10:
#         print("Very Cold")
#     elif 10 <= weather_input < 20:
#         print("Cold")
#     elif 20 <= weather_input < 30:
#         print("Pleasant")
#     elif 30 <= weather_input < 40:
#         print("Hot")
#     else:
#         print("Very Hot")
#
# weather_teller()
#
# def weather_teller():
#     try:
#         temperature = int(input("Enter the temperature in °C: "))
#         if temperature < 0:
#             print("Freezing Cold ❄️")
#         elif temperature < 10:
#             print("Very Cold 🧣")
#         elif temperature < 20:
#             print("Cold 🧥")
#         elif temperature < 30:
#             print("Pleasant 🌤️")
#         elif temperature < 40:
#             print("Hot ☀️")
#         else:
#             print("Very Hot 🔥")
#     except ValueError:
#         print("Please enter a valid number!")
#
# weather_teller()

# def table_five():
#     input_print = int(input("Enter a number:-- "))
#     count = 1
#     for i in range(input_print, input_print*10+1, input_print):
#         print("the table of ",input_print,"*", count, "is :",i)
#         count+=1
#
# table_five()


# def print_statement():
#     user_input= int(input("Enter the Input:- "))
#     for i in range(user_input):
#         print("Hello World")
#
# print_statement()

# def print_natural_numbers():
#     user_input = int(input("Enter a number:- "))
#     for i in range(user_input+1):
#         if i==0:
#             continue
#         else:
#             print("The NATURAL NUMBERS",i)
#
# print_natural_numbers()


# def print_reverse():
#     user_input = int(input("Enter a number: "))
#     for i in range(user_input,0,-1):
#         print("REVERSE BRO",i)
#
#
# print_reverse()
#

#
# def sum_n_terms():
#     user_input = int(input("Enter a number:- "))
#     sum=0
#     for i in range(user_input+1):
#         sum+=i
#         print(sum)
#     print("SUm upto",user_input,"is",sum)
#
# sum_n_terms()


# def factorial(n):
#     product = 1
#     if n == 0:
#         return 1
#     else:
#         for i in range(n):
#             product *= i + 1
#         print(product)
#         return None
#
# factorial(4)



# def sum_even_odd_numbers():
#     user_input = int(input("Enter a number:- "))
#     even_sum, odd_sum = 0,0
#     for i in range(user_input+1):
#         if i %2==0:
#             even_sum+=i
#         else:
#             odd_sum+=i
#
#     print("THE ODD SUM IS", odd_sum)
#     print("THE EVEN SUM IS", even_sum)

# sum_even_odd_numbers()


# def check_number_sign():
#     num = int(input("Enter a number: "))
#     # Write logic to check positive, negative or zero
#     if num >0:
#         print("Number is positive")
#     elif num < 0:
#         print("Number is negative")
#     else:
#         print("Number is zero")
#
# check_number_sign()
#
# def check_divisible_by_3_and_5():
#     num = int(input("Enter a number: "))
#     # Write logic using logical operators
#     if num % 3 == 0 and num % 5 == 0:
#         print("Number is divisible by 3 and 5")
#     else:
#         print("Number is not divisible by 3 and 5")
#
# check_divisible_by_3_and_5()
#
#
# def check_age_eligibility():
#     age = int(input("Enter your age: "))
#     # Use multiple conditions (if-elif ladder)
#     if age >= 18:
#         print("You are eligible to vote")
#     elif age >=16:
#         print("You are eligible to drive but not vote")
#     else:
#         print("You cannot vote or drive yet.")
#
#
# check_age_eligibility()
#
# def find_largest_smallest():
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))
#     c = int(input("Enter third number: "))
#     # Compare using if-elif or max(), min()
#     if a>b and a>c:
#         print("Largest number is ",a)
#     elif b>a and b>c:
#         print("Largest number is ",b)
#     else:
#         print("Largest number is ",c)
#
#     if a<b and a<c:
#         print("Smallest number is ",a)
#     elif b<a and b<c:
#         print("Smallest number is ",b)
#     else:
#         print("Smallest number is ",c)
#
#
# find_largest_smallest()
#
# def check_first_last_same():
#     text = input("Enter a string: ")
#     # Compare first and last characters
#     if text[0] == text[-1]:
#         print("String is same")
#     else:
#         print("String is different")
# check_first_last_same()
#
#
# def print_grade():
#     marks = int(input("Enter your marks: "))
#     if marks >= 90:
#         print("Grade is A")
#     elif marks >= 80:
#         print("Grade is B")
#     elif marks >= 70:
#         print("Grade is C")
#     else:
#         print("Fail")
#
# print_grade()

# def print_numbers_skip_five():
#     # Print 1–50 numbers, skipping multiples of 5
#     text = int(input("Enter a number: "))
#     for i in range(text+1):
#         if i % 5 == 0:
#             continue
#         else:
#             print("The Number is", i)
#
#
# print_numbers_skip_five()


# def print_table():
#     # Print table of any number (formatted)
#     text = int(input("Enter a number: "))
#     for i in range(1,11):
#         print("The multiple of ", text , 'x' ,i, '=', text*i )
#
# print_table()


# def sum_n_terms():
#     text = int(input("Enter a number: "))
#     sum=0
#     for i in range(text+1):
#         sum+=i
#     print("THE SUM UPTO ",text,"TERMS", sum)
#
# sum_n_terms()

# def pattern_triangle():
#     text = int(input("Enter a number: "))
#     for i in range(1,text+1):
#         for j in range(1,i+1):
#             print("* ",end=" ")
#         print("")
#
# pattern_triangle()

# def pattern_triangle():
#     text = int(input("Enter a number: "))
#     for i in range(text,0,-1):
#         for j in range(1,i+1):
#             print("* ",end=" ")
#         print("")
#
# pattern_triangle()

# def reverse_count():
#     num = int(input("Enter a number: "))
#     for i in range(num, 0, -1):
#         print(i)
#
# reverse_count()

# def reverse_string():
#     # Accept a string and print it in reverse
#     string = str(input("Enter a string: "))
#     string2= ""
#     for i in range(len(string)-1,-1, -1):
#         # print(string[i])
#         string2+=string[i]
#     print(string2)
#
#
# reverse_string()


# def palindrome():
#     num = input("Enter a number: ")
#     left,right =0,len(num)-1
#     while left < right:
#         while left<right and not num[left].isalnum():
#             left+=1
#         while right>left and not num[right].isalnum():
#             right-=1
#         if num[left].lower()!= num[right].lower():
#
#             print("NOt palindrome")
#             return False
#         left,right = left+1,right-1
#     print("Palindrome ✅")
#     return True
#
# palindrome()


# def count_vowels_consonants_digits_spaces():
#     text = input("Enter a string: ")
#
#     vowels = consonants = digits = spaces = 0
#     for ch in text:
#         # Convert to lowercase to simplify comparison
#         ch = ch.lower()
#
#         if ch in ['a', 'e', 'i', 'o', 'u']:
#             vowels += 1
#         elif 'a' <= ch <= 'z':
#             consonants += 1
#         elif '0' <= ch <= '9':
#             digits += 1
#         elif ch == ' ':
#             spaces += 1
#
#     print("Vowels:", vowels)
#     print("Consonants:", consonants)
#     print("Digits:", digits)
#     print("Spaces:", spaces)
#
# count_vowels_consonants_digits_spaces()

#
# def replace_spaces_with_underscores():
#     # Replace all spaces in a string with underscores
#     text = input("Enter a string: ")
#     new_text= ""
#     # your logic here
#     for ch in text:
#         if ch == " ":
#             new_text +="_"
#         else:
#             new_text +=ch
#     print("The NEw TEXT STRING IS :", new_text)
#
# replace_spaces_with_underscores()


# def print_even_index_characters():
#     # Print only the characters at even indexes
#     text = str(input("Enter a string: "))
#     result = ""
#     # your logic here
#     for i in range(len(text)):
#         if i%2==0:
#             result += text[i]
#
#     print(result)
#
# print_even_index_characters()


# def char_frequency():
#     # Find frequency of each character in the string
#     text = input("Enter a string: ")
#     count = {}
#     # your logic here
#     for i in range(len(text)):
#         ch = text[i]
#         if ch in count:
#             count[ch]+=1
#         else:
#             count[ch]=1
#
#     for ch in count:
#         print("THe count of ",ch,"is ",count[ch])
#
# char_frequency()

#
# def sum_and_average():
#     # Accept 10 integers → store in a list → print sum and average
#     sum=0
#     avg=1
#     numbers = []
#     for i in range(10):
#         num = int(input(f"Enter number {i+1}: "))
#         numbers.append(num)
#         # for j in range(len(numbers)):
#         sum += numbers[i]
#         avg = sum/len(numbers)
#     print(f"The sum is: {sum}")
#     print(f"The Average is: {avg}")
#
#
# sum_and_average()


# def print_even_elements():
#     # Print only the even elements of the list
#     numbers = list(map(int, input("Enter numbers separated by space: ").split()))
#     new_number = []
#     for number in numbers:
#         if number % 2 == 0:
#             new_number.append(number)
#     print(f"THE EVEN INDEX ELEMENTS ARE: {new_number}")
#
# print_even_elements()


# def find_max_min_second_largest():
#     # Find maximum, minimum, and 2nd largest element in a list
#     numbers = list(map(int, input("Enter numbers separated by space: ").split()))
#     min = numbers[0]
#     max = numbers[0]
#     for i in range(1, len(numbers)):
#         if numbers[i]>max:
#             max = numbers[i]
#         elif numbers[i]<min:
#             min = numbers[i]
#     print("The maximum number is ", max)
#     print("The minimum number is ", min)
#
# find_max_min_second_largest()

# def remove_duplicates():
#     # Remove duplicates manually from a list
#     unique_list = []
#     numbers = list(map(int, input("Enter numbers separated by space: ").split()))
#     for i in range(len(numbers)):
#         if numbers[i] not in unique_list:
#             unique_list.append(numbers[i])
#
#     print(unique_list)
#
#
# remove_duplicates()

# def list_to_tuple():
#     # Convert list → tuple and explain the difference
#     numbers = list(map(int, input("Enter numbers separated by space: ").split()))
#     print("THE LIST IS ",numbers)
#     new_tuple = tuple(numbers)
#     print("The TUPLE is ",new_tuple)
#
# list_to_tuple()


# def common_elements():
#     # Take 2 lists and print all common elements
#     list1 = list(map(int, input("Enter first list (space separated): ").split()))
#     list2 = list(map(int, input("Enter second list (space separated): ").split()))
#     new_list=[]
#     for i in list1:
#         if i in list2:
#             new_list.append(i)
#
#     print("THE NEW LIST IS:",new_list)
#
# common_elements()

# def create_person_dict():
#     n= int(input("Enter the Key Values pair count: "))
#     new_dict ={}
#     for i in range(n):
#         key = input("Enter the key: ")
#         value = input("Enter the value: ")
#         new_dict[key] = value
#         print("Key",key, "Value",value)
#
#     print(new_dict)
#
# create_person_dict()

# def find_oldest_youngest():
#     # Input: dictionary of people with ages
#     n = int(input("Enter the key values pair count: "))
#     largest = -1
#     smallest = 10000000
#     new_dict = {}
#     oldest = ""
#     youngest = ""
#     for i in range(n):
#         key = str(input("Enter key : "))
#         value = int(input("Enter value: "))
#         new_dict[key] = value
#         if value > largest:
#             largest = value
#             oldest = key
#         if value<smallest:
#             smallest = value
#             youngest = key
#     print("Oldest is:", oldest, "with age", largest)
#     print("Youngest is:", youngest, "with age", smallest)
#
# find_oldest_youngest()


# def char_frequency_dict():
#     text = input("Enter a string: ")
#     count={}
#     for char in text:
#         if char not in count:
#             count[char] = 1
#         else:
#             count[char] += 1
#
#     print(count)
#
# char_frequency_dict()

# def merge_dict():
#     dict1 = {'a': 1, 'b': 2}
#     dict2 = {'b': 3, 'c': 4}
#     dict1.update(dict2)
#     print(dict1)
#
# merge_dict()

# def remove_duplicates_with_set():
#     n = int(input("Enter number of key-value pairs: "))
#     new_dict = {}
#     seen_values = set()
#
#     for _ in range(n):
#         key = input("Enter key: ")
#         value = input("Enter value: ")
#
#         if value not in seen_values:
#             new_dict[key] = value
#             seen_values.add(value)
#
#     print("Dictionary after removing duplicate values:", new_dict)
#
#


# def is_prime():
#     # Check if a number is prime
#     num = int(input("Enter a number: "))
#     # your logic here
#     if num >1:
#         for i in range(2, num+1):
#             if num%i == 0 and num%1 == 0:
#                 return False
#             else:
#                 return True
#     else:
#         print("Not a prime number")
#
# is_prime()

#
# def factorial(n):
#     product = 1
#     if n == 0:
#         return 1
#     else:
#         for i in range(n):
#             product *= i + 1
#     print(product)
#     return product
#
# factorial(5)


# def sum_of_even():
#     # Takes a list → returns sum of even numbers
#     numbers = list(map(int, input("Enter numbers (space separated): ").split()))
#     sum = 0
#     for number in numbers:
#         if number % 2 == 0:
#             sum += number
#     print(sum)
#
# sum_of_even()


#
# def palindrome():
#     num = input("Enter a number: ")
#     left,right =0,len(num)-1
#     while left < right:
#         while left<right and not num[left].isalnum():
#             left+=1
#         while right>left and not num[right].isalnum():
#             right-=1
#         if num[left].lower()!= num[right].lower():
#
#             print("NOt palindrome")
#             return False
#         left,right = left+1,right-1
#     print("Palindrome")
#     return True
#
# palindrome()
#
#

# def find_largest_smallest():
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))
#     c = int(input("Enter third number: "))
#     # Compare using if-elif or max(), min()
#     if a>b and a>c:
#         print("Largest number is ",a)
#     elif b>a and b>c:
#         print("Largest number is ",b)
#     else:
#         print("Largest number is ",c)
#
#     if a<b and a<c:
#         print("Smallest number is ",a)
#     elif b<a and b<c:
#         print("Smallest number is ",b)
#     else:
#         print("Smallest number is ",c)
#
#
# find_largest_smallest()

#
# def student_marks_program():
#     # Takes student names & marks → stores in dictionary
#     n = int(input("Enter number of students: "))
#     if n>0:
#         students = {}
#         highest = 0
#         topper = ""
#         total = 0
#
#         for i in range(n):
#             name = input("Enter student name: ")
#             marks = float(input("Enter marks: "))
#             students[name] = marks
#             if marks> highest:
#                 highest = marks
#                 topper = name
#             total += marks
#         average = total / n
#
#         print("The Student ",topper,"highest marks are",highest)
#         print("The average marks are",average)
#     else:
#         print("Please enter a valid INPUT")
#
# student_marks_program()


# def safe_divide():
#     try:
#         a = int(input("Enter the value of a: "))
#         b = int(input("Enter the value of b: "))
#         answer = a / b
#         print(answer)
#         return answer
#     except ZeroDivisionError:
#
#         print( "Cannot divide by zero.")
#         return None
#
# safe_divide()


# def greet(name):
#     print("Hello,", name)
#
# name = input("What is your name? ")
# greet(name)

# def sum_all(*args):
#     print( sum("The sum is, " ,args))
#
# sum_all(1,2,3,4,5,6,7,8,9)
#
# def print_user_info(**kwargs):
#     for key, value in kwargs.items():
#         print(key, ":", value)
#
# print_user_info(name="Ahsam", age=23)


# def test_decorator(new_function):
#     def wrapper():
#         print("START")
#         new_function()
#         print("END")
#     return wrapper
#
# @test_decorator
# def new_function():
#     print("RUNNING")
#
# new_function()


# def outer_function():
#     def inner_function():
#         print("Hello from inner")
#     return inner_function
#
# fn = outer_function()
# fn()

"""                                 OOP PRACTICE                            """

# class BankAccount:
#     def __init__(self, account_no, balance):
#         # Initialize account number and balance
#         self.account_no = str(account_no)
#         self.balance = int(balance)
#
#     def deposit(self, amount):
#         # Add amount to balance
#         self.balance += amount
#         print("NEW BALANCE = ",self.balance)
#
#     def withdraw(self, amount):
#         # Subtract amount from balance if sufficient
#         if amount <= self.balance:
#             self.balance-= amount
#             print("AMOUNT AFTER WITHDRAW = ",self.balance)
#         else:
#             print("You don't have enough money to withdraw")
#
#     def display_balance(self):
#         # Print current balance
#         print("THE BALANCE FOR ", self.account_no ,"IS =", self.balance)
#
#
# bal1=BankAccount("ABSD123", 100)
# bal2=BankAccount("EFGH2345", 200)
# bal1.display_balance()
# bal1.deposit(500)
# bal1.withdraw(200)
# bal1.display_balance()
# bal2.display_balance()
# bal2.deposit(11000)
# bal2.withdraw(20000)
# bal2.display_balance()
# Input hints:
# account_no: str or int
# balance: float or int
# Operations: deposit and withdraw amounts


# class Car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year
#
#     def display_info(self):
#         print(f"Brand: {self.brand}, Model: {self.model}, Year: {self.year}")
#
#
# class ElectricCar(Car):
#     def __init__(self, brand, model, year, battery_capacity):
#         super().__init__(brand, model, year)
#         self.battery_capacity = battery_capacity
#
#     def display_info(self):
#         super().display_info()
#         print(f"Battery Capacity: {self.battery_capacity} kWh")
#
#
# # Taking Input from User
# brand = input("Enter Car Brand: ")
# model = input("Enter Car Model: ")
# year = int(input("Enter Car Year: "))
# battery = int(input("Enter Battery Capacity (kWh): "))
#
# car = ElectricCar(brand, model, year, battery)
# car.display_info()

# class Student:
#     def __init__(self, name, marks):
#         # Initialize student name and marks
#         self.name = name
#         self.marks = marks
#
#     @classmethod
#     def from_input(cls):
#         # Take name and marks from user input and return Student object
#         name= input("Enter Student Name: ")
#         marks = int(input("Enter Student Marks: "))
#         return cls(name, marks)
#
#     @staticmethod
#     def is_passing(marks):
#         status=""
#         # Return True if marks >= 40, else False
#         if marks>=40:
#             status = "Pass"
#             return status
#         else:
#             status = "Fail"
#             return status
#
#     def display(self):
#         # Print name, marks, and whether passing or not
#         if self.marks>=40:
#
#             print(f"CONGRATULATION {self.name}, {Student.is_passing(self.marks)}:)")
#         else:
#             print(f"BETTER LUCK {self.name},TRY NEXT TIME YOU ARE  {Student.is_passing(self.marks)}(:")
#
# strength =  int(input("Enter Strength: "))
# for i in range(strength):
#     student = Student.from_input()
#     student.display()

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @classmethod
    def from_input(cls):
        # Notice we use cls -> so whichever class calls this,
        # we create an object of *that* class (not always Student).
        name = input("Enter Student Name: ")
        marks = int(input("Enter Student Marks: "))
        return cls(name, marks)

    @staticmethod
    def is_passing(marks):
        return "Pass" if marks >= 40 else "Fail"

    def display(self):
        result = Student.is_passing(self.marks)
        print(f"{self.name} → Marks: {self.marks} → Result: {result}")


# -------------------------------------------------
# Subclass 1 → TopperStudent (for high-scoring students)
# -------------------------------------------------
class TopperStudent(Student):
    def display(self):
        # Override display behavior (different output style)
        result = Student.is_passing(self.marks)
        print(f"🏅 TOPPER: {self.name} → Score: {self.marks} → Result: {result}")


# -------------------------------------------------
# Subclass 2 → WeakStudent (for low-scoring students)
# -------------------------------------------------
class WeakStudent(Student):
    def display(self):
        result = Student.is_passing(self.marks)
        print(f"⚠️ WEAK STUDENT: {self.name} → Marks: {self.marks} → Result: {result}")


# -------------------------------------------------
# Testing the behavior of cls in @classmethod
# -------------------------------------------------
print("\nCreating a Regular Student:")
s1 = Student.from_input()
s1.display()

print("\nCreating a Topper Student:")
s2 = TopperStudent.from_input()   # cls = TopperStudent
s2.display()                       # So object returned is TopperStudent

print("\nCreating a Weak Student:")
s3 = WeakStudent.from_input()     # cls = WeakStudent
s3.display()                       # So object returned is WeakStudent
