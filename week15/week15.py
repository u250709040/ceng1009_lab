#--------- Exercise 1 ----------#
from itertools import chain

# def divide(a, b):
#     try:
#         print("başlıyor")
#         result = a / b
#         print("result:", result)
#     except ZeroDivisionError:
#         print("you can not make zero division")
#     print("program finished")
#
# divide(5, 0)
# divide(10, 4)

#--------- Exercise 2 ----------#

# def readposint():
#     while True:
#         text = input("Enter a positive integer: ")
#         try:
#             n = int(text)
#             if n > 0:
#                 return n
#             else:
#                 print(n,"is not a positive integer")
#         except ValueError:
#             print(text,"is not a positive integer, try again")
#
# number = readposint()
# print("the number you entered is",number)

#--------- Exercise 3 ----------#

# def calculate(text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "Hatalı ifade"
#     op = parts[1]
#     try:
#         a = float(parts[0])
#
#         b = float(parts[2])
#         if op == "+":
#             result = a + b
#         elif op == "-":
#             result = a - b
#         elif op == "*":
#             result = a * b
#         elif op == "/":
#             result = a / b
#         else:
#             return "Bilinmeyen ifade"
#
#     except ValueError:
#         return "Not a number"
#     except ZeroDivisionError:
#         return "You can't divide by zero"
#     return int(result)
#
# while True:
#     text = input("Operation(To quit press q): ")
#     if text == "q":
#         break
#     print(calculate(text))

#--------- Exercise 4 ----------#

# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Index out of range")
#     except ZeroDivisionError:
#         print("You can't divide by zero")
#     else:
#         print("Result is ", result)
#     finally:
#         print("Program finished")
#
# nums = [4,0,5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 2)
# process(nums, 7)

#--------- Exercise 5 ----------#

prices = {"elma": 10 , "muz": 15, "kiraz": 20}
cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}

def totalCost(price, cart):
    total = 0
    for item in cart:
        try:
            quantity = int(cart[item])
            total += prices[item] * quantity
        except ValueError:
            print("Invalid cart item")
        except KeyError:
            print("The key is not found")
        return total

print("total cost is:", totalCost(prices, cart))
