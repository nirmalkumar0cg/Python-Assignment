# Tuples in Python
# Problem 1 — Easy
# Problem Statement: Create a tuple containing the numbers 4, 7, and 9, then print the tuple. Input: No input. Output:
# (4, 7, 9)

# t = (4,7,9)
# print(t)

# Problem 2 — Easy
# Problem Statement: Given a tuple of four colors, print its first and last elements. Input: ("red", "blue", "green", "yellow") Output:
# red
# yellow

# t = ("red","blue","green","yellow")
# print(t[0])
# print(t[-1])

# Problem 3 — Easy
# Problem Statement: Given a tuple of numbers, print the number of elements in it. Input: (12, 5, 8, 20, 3) Output:
# 5

# t = (12,5,8,20,3)
# print(t[1])

# Problem 4 — Easy
# Problem Statement: Given a tuple of fruits and a fruit name, print True if the fruit is in the tuple; otherwise print False. Input:

# ("apple", "mango", "pear")
# mango
# Output:
# True

# t=("apple","mango","pear")
# print("mango" in t)

# Problem 5 — Easy
# Problem Statement: Given a tuple of six numbers, print the elements from index 1 up to, but not including, index 4. Input: (2, 4, 6, 8, 10, 12) Output:
# (4, 6, 8)

# t = (2,4,6,8,10,12)
# print(t[1:4])

# Problem 6 — Intermediate
# Problem Statement: Given two tuples, join them in order and print the resulting tuple. Input:

# (1, 3, 5)
# (2, 4)
# Output:
# (1, 3, 5, 2, 4)

# t1 = (1,3,5)
# t2 = (2,4)
# print(t1+t2) 

# Problem 7 — Intermediate
# Problem Statement: Given a tuple and a number, repeat the tuple that many times and print the result. Input:
# ("ha", "ho")
# 3
# Output:
# ('ha', 'ho', 'ha', 'ho', 'ha', 'ho')

# t = ("ha","ho")
# print(t*3)

# Problem 8 — Intermediate
# Problem Statement: Given a tuple of numbers and a target number, print how many times the target appears. Input:

# (5, 2, 5, 7, 5, 9)
# 5
# Output:
# 3

# t = (5,2,5,7,5,9)
# target = 5 
# print(t.count(target))

# Problem 9 — Intermediate
# Problem Statement: Given a tuple of numbers, print the smallest, largest, and sum of its values, each on a separate line. Input: (14, 3, 9, 6) Output:
# 3
# 14
# 32

# t = (14,3,9,6)
# print(max(t))
# print(min(t))
# print(sum(t))

# Problem 10 — Intermediate
# Problem Statement: Given a tuple of a person's name, age, and city, unpack the values and print each on a separate line in that order. Input: ("Mina", 21, "Pune") Output:

# Mina
# 21
# Pune

# t = ("Mina",21,"Pune")

# name,age,city = t

# print(name)
# print(age)
# print(city)

# Problem 11 — Challenging
# Problem Statement: Given a tuple of numbers, print a new tuple with its elements in reverse order using slicing. Input: (3, 6, 9, 12, 15) Output:
# (15, 12, 9, 6, 3)

# t = (15,12,9,6,3)

# print(t[-1::-1])

# Problem 12 — Challenging
# Problem Statement: Given a tuple of numbers, unpack the first value, the middle values, and the last value. Print them on separate lines. The middle values must be printed as a list. Input: (10, 20, 30, 40, 50) Output:
# 10
# [20, 30, 40]
# 50

t = (10,20,30,40,50)

# t_first=t[0]
# t_middle =t[(len(t)//2)]
# t_last = t[-1]

# print(t_first,t_middle,t_last)

# Problem 13 — Challenging
# Problem Statement: Given a tuple of numbers and a value to find, print the index of the value's first occurrence. Input:

# (8, 4, 6, 4, 2)
# 4
# Output:
# 1

# t=(8,4,6,4,2)
# print(t.index(4))

# Problem 14 — Challenging
# Problem Statement: Given a tuple of numbers, create and print a new tuple with the value 25 added to its end. Do not change the original tuple in place. Input: (5, 10, 15, 20) Output:
# (5, 10, 15, 20, 25)

# t = (5,10,15,20)
# new_t = (25,)
# print(t+new_t)

# Problem 15 — Challenging
# Problem Statement: Given two numbers, swap their values using tuple unpacking. Print the swapped values on separate lines. Input:
# 7
# 12
# Output:
# 12
# 7

# a=1
# b=10
# a,b=b,a
# print(a,b)
