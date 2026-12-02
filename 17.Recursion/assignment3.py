# 1. Print a Message N Times
# Write a recursive function that accepts a message and a positive integer n. Print the message exactly n times.

# Example:

# Input: message = "Hello", n = 3
# Output:
# Hello
# Hello
# Hello

# def repeat(n):
#     if n == 0:
#         return
#     print('hello')
#     repeat(n-1)
    
# repeat(3)
    

# 2. Print Even Numbers from 2 to N
# Write a recursive function that accepts a positive integer n and prints all even numbers from 2 up to n.

# Example:

# Input: n = 10
# Output: 2 4 6 8 10

# def even_num(n):
#     if n == 2:
#         return 2
#     else:
#         return n,even_num(n-2)
    
# print(even_num(10))



# 3. Find the Sum of Odd Numbers from 1 to N
# Write a recursive function that accepts a positive integer n and returns the sum of all odd numbers from 1 to n.

# Example:

# Input: n = 7
# Output: 16

# def sum_of_odd(n):
#     if n == 1:
#         return 'fdcfs'
#     else:
#         if n%2!=0:
#             return n
#         sum_of_odd(n-1)       
# print(sum_of_odd(7))


# 4. Count How Many Times a Digit Appears
# Write a recursive function that accepts a non-negative integer number and a digit target. Return how many times the target digit appears in the number.

# Do not convert the number into a string.

# Example:

# Input: number = 52525, target = 5
# Output: 3


# 5. Find the Product of Digits
# Write a recursive function that accepts a non-negative integer and returns the product of its digits.

# Example:

# Input: 234
# Output: 24
# 6. Find the First Digit of a Number
# Write a recursive function that accepts a non-negative integer and returns its first (leftmost) digit.

# Do not convert the number into a string.

# Example:

# Input: 5837
# Output: 5


# 7. Check Whether a Number Contains a Digit
# Write a recursive function that accepts a non-negative integer number and a digit target. Return True if the target digit appears in the number. Otherwise, return False.

# Do not convert the number into a string.

# Example:

# Input: number = 4826, target = 8
# Output: True


# 8. Find the Length of a String
# Write a recursive function that accepts a string and returns the number of characters in it.

# Do not use len(), loops, or slicing.

# Example:

# Input: "coding"
# Output: 6


# 9. Count Vowels in a String
# Write a recursive function that accepts a string and returns the total number of vowels (a, e, i, o, u).

# Assume the input contains lowercase English letters only.

# Do not use loops or slicing.

# Example:

# Input: "education"
# Output: 5



# 10. Check Whether a String Is a Palindrome
# Write a recursive function that accepts a string and returns True if it reads the same forward and backward. Otherwise, return False.

# Do not use loops or slicing. The first function call should accept only the word. You may create an inner helper function to compare characters.

# Example:

# Input: "level"
# Output: True

