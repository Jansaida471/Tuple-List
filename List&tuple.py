# 1. Add all elements of a list.
list=[10,20,30,40]
print(sum(list))
# 2. Find max and min in a list.
list=[10,20,30,40]
print(max(list))
print(min(list))
# 3. Count even and odd numbers in a list.
list=[10,3,20,5,30,9,40]
even=len([x for x in list if x%2==0 ])
odd=len([x for x in list if x%2 !=0])
print(even)
print(odd)
# 4. Reverse a list without using reverse().
list=[10,3,20,5,30,9,40]
rev=list[::-1]
print(rev)
# 5. Remove duplicates from list.
# num=[10,3,20,5,30,9,9,3,2,2,40]
# unique=list(set(num))
# print(unique)

# 6. Sort a list of strings by length.
words = ["apple", "kiwi", "banana", "cherry"]
words.sort(key=len)
print(words)

# 7. Find the second largest number in the list.
nums = [10, 40, 20, 60, 30]
nums.sort()
print("Second largest:", nums[-2])

# 8. Find sum of all nested list elements.
nested = [[1, 2, 3], [4, 5], [6]]
total=sum(sum(inner) for inner in nested)
print(total)
# 9. Check if two lists are equal.
a=[1,2,3]
b=[1,2,3]
print(a==b)
# 10. Merge two lists and sort them.
a=[1,2,3,4]
b=[2,3,5,6]
mer=sorted(a+b)
print(mer)
# # 11. Convert tuple to list and back.
# a=(1,2,3,4,5)
# lis=list(a)
# tup=tuple(lis)
# print(lis)
# print(tup)
# 12. Check if the tuple contains a value.
a=(1,2,3,4)
print(2 in a)
# 13. Unpack a tuple into variables
tup=(1,2,3)
a,b,c=tup
print(a,b,c)

# 14. Create a list of squares using comprehension.

squares = [x**2 for x in range(1, 6)]
print(squares)

# 15. Count how many times a number appears in a list.
nums = [1, 2, 3, 2, 4, 2]
print(nums.count(2))

# 16. Find index of element in tuple.
t = (10, 20, 30, 40)
print(t.index(30))

# 17. Slice a tuple from index 1 to 3.
t = (10, 20, 30, 40, 50)
print(t[1:4])

# 18. Replace element in list with another.
nums = [1, 2, 3, 4]
nums[2] = 99
print(nums)

# 19. Filter only strings from mixed lists.
items = [10, "apple", 3.14, "banana", True]
strings = [x for x in items if isinstance(x, str)]
print(strings)

# 20. Take input of the list from the user and print sum.
nums = list(map(int, input("Enter numbers separated by space: ").split()))
print("Sum:", sum(nums))

