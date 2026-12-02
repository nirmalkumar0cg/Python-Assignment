# Create a list of five numbers and print the first and last elements.

# l = ['a','b','c','d','e']
# print(l[-1])

# Create a list of five names. Update the second name.

# l = ['govind','nirmal','krish','keshav','abhimanu']
# l[1]='aman'
# print(l)

# Traverse a list of numbers using a for loop and print each number.

# l = ['a','b','c','d','e','f']

# for i in l:
#     print(i)

# Add an element using append(), insert(), and extend(). Observe the difference.

# l=['a','b','c']
# l.append(['d','l'])
# l.insert(0,'e')
# l.extend(['f','g'])
# print(l)

# Remove an element using remove() and pop().

# l=['a','b','c']

# l.remove('b')
# l.pop(0)
# print(l)


# Check whether a given value exists in a list using in.

# l = ['a','b','c','d','e','f']
# print('c' in l)
# print('k' in l)

# Find the length of a list without manually counting its elements.

# l = ['a','b','c','d','e','f']
# print(len(l))

# Given a list of ten numbers, print the first five elements using slicing.

# l=[1,2,3,4,5,6,7,8,9,10]
# print(l[0:6])

# Given a list, print every second element using slicing.

# l=[1,2,3,4,5,6,7,8,9,10]
# print(l[0::2])

# Reverse a list using slicing without changing the original list.
# l=[1,2,3,4,5,6,7,8,9,10]
# print(l[-1::-1])

# Create a nested list containing three rows of three numbers. Print the middle element.

# l=[[1],[3],[5]]
# print(l[1][0])

# Traverse a 2D list using nested loops and print it in row-and-column format.

# l=[
#     [1,2],
#     [10,20],
#     [100,200]
# ]
# count=0
# for i in l:
#     print('row',count)
#     count+=1
#     for j in i:
#         print('column',j)
        

# Create a 2 × 2 matrix and calculate the sum of all its elements.

# l=[
#     [1,2,5],
#     [3,4]
# ]
# sum=0
# for i in l:
#     for j in i:
#         sum+=j
# print(sum)

# Create two 2 × 2 matrices and add them using nested loops.

# matrix1 = [
#     [2, 4],
#     [6, 8]
# ]

# matrix2 = [
#     [1, 3],
#     [5, 7]
# ]

# result = []

# for i in range(len(matrix1)):
#     row = []
#     for j in range(len(matrix1[i])):
#         row.append(matrix1[i][j]+matrix2[i][j])
#     result.append(row)
# print(result)
        
        
l = [2,1,4,67,8,8,6,5,44,3,8,3,8,2,2,23,3,545,56,65,56546]
# l.insert(8888,'k')
# print(l[2])

# l.extend([70,90,[30,50]])
# print(l)

# l.append()

# l.insert(345,'g')
# l.pop(9999)
# l.remove('l')
# del l [1:3]
# print(l.count('g'))
# l.sort(reverse=True)
# l.sort()
# l.reverse()
# print(l)
# a ='hello'
# print(a[-1::-1])

# print(l.index(67))

# print(l.count(8))
# l.sort(reverse=True)
# l.reverse()
# print(l)

# marks = [
#     [10,22,30],
#     [30,40,90],
#     [50,89,90]
# ]

# for i in range(len(marks)):
#     sum = 0
#     avg = []
#     for j in range(len(marks[i])):
#         sum+=marks[i][j] 
#         avg.append(sum/len(marks[i]))

# sum1=0
# for i in range(len(avg)):
#     sum1+=avg[i]
# avg_of_avg = sum1/len(avg)
# print(avg_of_avg)
        

owners = ["Jenny", "Alexus", "Sam", "Grace"]
dogs_names = ["Elphonse", "Dr. Doggy DDS"]
names_and_dogs_names = zip(owners,dogs_names)

list_of_names_and_dogs_names = list(names_and_dogs_names)

print(list_of_names_and_dogs_names)