1.Write a function remove_duplicates(arr) that returns a list with duplicates removed (order 
preserved). 
Examples: 
Input: [1, 2, 2, 3] → Output: [1, 2, 3] 
Input: [4, 4, 4, 4] → Output: [4] 

def remove_duplicates(arr):
    l = []
    for i in arr:
        if i not in l:
            l.append(i)
    return l
l=[1, 2, 2, 3]
print(remove_duplicates(l))

2.Write a function left_rotate_by_one(arr) that rotates the array left by one position. 
Examples: 
Input: [1, 2, 3, 4] → Output: [2, 3, 4, 1] 
Input: [5] → Output: [5]

def left_rotate_by_one(arr):
    if not arr: 
        return []
    return arr[1:] + arr[:1]
print(left_rotate_by_one([1, 2, 3, 4]))

3.Write a function left_rotate(arr, k) that rotates the array to the left by k positions. 
Example: 
Input: [1, 2, 3, 4, 5], k = 2 → Output: [3, 4, 5, 1, 2] 

def left_rotate(arr, k):
    if not arr: 
        return []
    k = k % len(arr)  
    return arr[k:] + arr[:k]
print(left_rotate([1, 2, 3, 4, 5], 2))

4.Write a function to check if an array is sorted in non-decreasing order. 
Examples: 
Input: [1, 2, 2, 3] Output: True 
Input: [2, 3, 1] Output: False 

def is_sorted(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True
print(is_sorted([2, 3, 1]))

5.Given a string, count how many vowels (a, e, i, o, u) are in it (case-insensitive). 
Example 
Input: "Hello World" 
Output: 3 (the vowels are e, o, o)

def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in s:
        if ch in vowels:
            count += 1
    return count
print(count_vowels("Hello World"))

6.Write a function count_even_odd(arr) that counts the number of even and odd elements. 
Examples: 
Input: [1, 2, 3, 4, 5, 6] → Output: (3, 3) 
Input: [2, 4, 6] → Output: (3, 0)
def count_even_odd(arr):
    even_count = 0
    odd_count = 0
    for num in arr:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return (even_count, odd_count)
print(count_even_odd([1, 2, 3, 4, 5, 6]))


7.Find Unique Elements in Two Arrays 
Return all elements that appear in only one of the two input arrays. 
Examples: 
Input: [1, 2, 3], [3, 4, 5] → Output: [1, 2, 4, 5]

def unique_elements(arr1, arr2):
    set1, set2 = set(arr1), set(arr2)
    return [x for x in arr1 if x not in set2] + [y for y in arr2 if y not in set1]
print(unique_elements([1, 2, 3], [3, 4, 5]))

8.Write a function find_min_max(arr) that returns the smallest and largest elements in the 
array. 
Examples: 
Input: [3, 5, 1, 8, 2] → Output: (1, 8) 
Input: [10, 20, -5, 0] → Output: (-5, 20)
def find_min_max(arr):
    if not arr: 
        return None 
    return (min(arr), max(arr))
print(find_min_max([3, 5, 1, 8, 2]))




