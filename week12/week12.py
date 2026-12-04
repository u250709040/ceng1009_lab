from unittest import result


# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
#
# a = [1, 2, 3, 4]
# b = ["red","green","blue"]
#
# combine_lists(a, b)

# def print_common_elements(list1, list2):
#     for element in list1:
#         if element in list2:
#             print(element)
#
#
# list_a = [1, 2, 3, 4, 5]
# list_b = [3, 4, 5, 6, 7]
#
# print_common_elements(list_a, list_b)
#
# def check_palindrome(lst):
#     reversed_list = []
#     for i in lst:
#         reversed_list.insert(0,i)
#     if lst == reversed_list:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#

# def second_largest(lst):
#     largest = max(lst)
#     second_largest = None
#     for number in lst:
#         if number != largest:
#             if second_largest is None or number > second_largest:
#                 second_largest = number
#     return second_largest
#
# a = [10,3 ,8,2]
# print(second_largest(a))


# def filter_range(a_list):
#     result = []
#     for item in a_list:
#         if 10 <= item <= 50:
#             result.append(item)
#     return result
#
# a = [5,10,25,50,51,33,8]
# print(filter_range(a))

# def interleaveString(s1, s2):
#     result = ""
#     for i in range(len(s1)):
#         result +=  s1[i] + s2[i]
#     return result
#
# print(interleaveString("cat", "dog"))

# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#     return total == n
#
# print(isStrong(5))

# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("Enter score: "))
# while score !=  -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     total = total + score
#     count = count + 1
#     score = int(input("Enter score: "))
#
# print("Passed: ", passed)
# print("Failed: ", failed)
# if count == 0:
#     print("no scores entered")
# else:
#     print("average score: ", total/count)

#
#
# def modify(x, numbers):
#
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
#
# a =     3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
# print(list3)