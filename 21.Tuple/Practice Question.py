# # Create a tuple containing five numbers and print it.
# five_num_tuple = (1,2,3,4,5)
# print(five_num_tuple)

# # Create a tuple containing your name, age, and city. Print each value using indexing.
# my_info = ('Nirmal Kumar',19,'Kalol')
# print(my_info[0])
# print(my_info[1])
# print(my_info[2])

# # Create a tuple of six fruits. Print the first, third, and last elements.
# fruits = ('apple','mango','strawberry','watermelon','pineapple')
# print(fruits[0])
# print(fruits[-1])
# print(fruits[2])

# Create a tuple of numbers from 1 to 10. Print the elements from index 2 to index 6 using slicing.

# collection_of_num = (1,2,3,4,5,6,7,8,9,10)
# print(collection_of_num[2:6])

# Reverse a tuple using slicing.

# collection_of_num = (1,2,3,4,5,6,7,8,9,10)

# print(collection_of_num[-1::-1])



# Join two tuples using the + operator.

# collection_of_num = (1,2,3,4,5,6,7,8,9,10)
# fruits = ('apple','mango','strawberry','watermelon','pineapple')

# print(collection_of_num+fruits)


# Repeat a tuple three times using the * operator.
# fruits = ('apple','mango','strawberry','watermelon','pineapple')

# print(fruits*3)


# Check whether the number 50 exists in a given tuple.

# nums = (1,23,34324,50,565)

# print(50 in nums)

# Count how many times the number 10 appears in a tuple.

# nums = (1,2,3,3410,10,10,23,45)

# print(nums.count(10))


# Find the smallest, largest, and total of all numbers in a tuple.

# collection_of_num = (1,2,3,4,5,6,7,8,9,10)

# print(max(collection_of_num))
# print(min(collection_of_num))
# print(sum(collection_of_num))



# Use a for loop to print every element of a tuple.

# collection_of_num = (1,2,3,4,5,6,7,8,9,10)

# for nums in collection_of_num:
#     print(nums)
    
# Create a tuple with one element and check its data type.

# one_element_tuple=(4) # class int
# one_element_tuple = (4,) # class tuple
# print(type(one_element_tuple))

# Try to change an element in a tuple. Observe the error and explain why it occurs.

# collection_of_num = (1,2,3,4,5,6,7,8,9,10)
# collection_of_num[3]=77
# print(collection_of_num)

#TypeError because unlike list tuples are immutable what you see is what you get

# Unpack a tuple containing a person's name, age, and marks into three variables.

# person = ('Nirmal',19,-1)

# name,age,marks = person

# print(name)
# print(age)
# print(marks)


# Swap two variables using tuple unpacking.

# a=10
# b=99

# a,b=b,a
# print(a)
# print(b)