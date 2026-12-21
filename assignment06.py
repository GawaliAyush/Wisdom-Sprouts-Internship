#1 Find the second-largest unique element without using sort() or max()
def second_largest(arr):
    first = second = float('-inf')

    for num in arr:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num

    return second if second != float('-inf') else None

print(second_largest([10, 20, 20, 8, 5]))
# Output: 10


#2 Find all pairs whose sum equals a given target
def find_pairs(arr, target):
    seen = set()
    pairs = set()

    for num in arr:
        complement = target - num
        if complement in seen:
            pairs.add(tuple(sorted((num, complement))))
        seen.add(num)

    return list(pairs)

print(find_pairs([2, 4, 3, 5, 7, 8], 10))
# Output: [(2, 8), (3, 7)]


#3 Move all zeros to the end without changing order
def move_zeros(arr):
    result = [x for x in arr if x != 0]
    result.extend([0] * (len(arr) - len(result)))
    return result

print(move_zeros([0, 1, 0, 3, 12]))
# Output: [1, 3, 12, 0, 0]


#4 Find the missing number from an array containing numbers 1 to N
def missing_number(arr, n):
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(arr)

print(missing_number([1, 2, 4, 5], 5))
# Output: 3


#5 Find all duplicate elements without nested loops
def find_duplicates(arr):
    seen = set()
    duplicates = set()

    for num in arr:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)

    return list(duplicates)

print(find_duplicates([1, 2, 3, 2, 4, 5, 1]))
# Output: [1, 2]


#6 Find the first non-repeating character in a string
from collections import Counter

def first_non_repeating(s):
    frequency = Counter(s)

    for char in s:
        if frequency[char] == 1:
            return char

    return None

print(first_non_repeating("aabbcde"))
# Output: c


#7 Check whether two strings are anagrams without sorted()
def are_anagrams(s1, s2):
    if len(s1) != len(s2):
        return False

    frequency = {}

    for char in s1:
        frequency[char] = frequency.get(char, 0) + 1

    for char in s2:
        if char not in frequency:
            return False

        frequency[char] -= 1

        if frequency[char] < 0:
            return False

    return True

print(are_anagrams("listen", "silent"))
# Output: True


#8 Merge two sorted arrays without using sort()
def merge_sorted(arr1, arr2):
    i = j = 0
    result = []

    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1

    result.extend(arr1[i:])
    result.extend(arr2[j:])

    return result

print(merge_sorted([1, 3, 5], [2, 4, 6]))
# Output: [1, 2, 3, 4, 5, 6]


#9 Rotate an array to the right by K positions
def rotate_array(arr, k):
    if not arr:
        return []

    k = k % len(arr)
    return arr[-k:] + arr[:-k] if k else arr[:]

print(rotate_array([1, 2, 3, 4, 5], 2))
# Output: [4, 5, 1, 2, 3]


#10 Find intersection of two arrays including duplicate occurrences
from collections import Counter

def intersection(arr1, arr2):
    count = Counter(arr1)
    result = []

    for num in arr2:
        if count[num] > 0:
            result.append(num)
            count[num] -= 1

    return result

print(intersection([1, 2, 2, 3], [2, 2, 4]))
# Output: [2, 2]

#11 Find the maximum sum of a contiguous subarray (Kadane's Algorithm)
def max_subarray_sum(arr):
    current = best = arr[0]

    for num in arr[1:]:
        current = max(num, current + num)
        best = max(best, current)

    return best

print(max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
# Output: 6


#12 Find the longest substring without repeating characters
def longest_substring(s):
    seen = {}
    left = 0
    longest = 0

    for right, char in enumerate(s):
        if char in seen and seen[char] >= left:
            left = seen[char] + 1

        seen[char] = right
        longest = max(longest, right - left + 1)

    return longest

print(longest_substring("abcabcbb"))
# Output: 3


#13 Find the longest common prefix among multiple strings
def longest_common_prefix(strs):
    if not strs:
        return ""

    prefix = strs[0]

    for word in strs[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]

            if not prefix:
                return ""

    return prefix

print(longest_common_prefix(["flower", "flow", "flight"]))
# Output: fl


#14 Group strings into anagram groups
from collections import defaultdict

def group_anagrams(words):
    groups = defaultdict(list)

    for word in words:
        key = tuple(sorted(word))
        groups[key].append(word)

    return list(groups.values())

print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
# Output: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]


#15 Find the Kth largest element in an unsorted array
import heapq

def kth_largest(arr, k):
    if k < 1 or k > len(arr):
        return None

    heap = arr[:k]
    heapq.heapify(heap)

    for num in arr[k:]:
        if num > heap[0]:
            heapq.heapreplace(heap, num)

    return heap[0]

print(kth_largest([3, 2, 1, 5, 6, 4], 2))
# Output: 5


#16 Check balanced parentheses using a stack
def balanced_parentheses(s):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}

    for char in s:
        if char in "({[":
            stack.append(char)

        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False

    return len(stack) == 0

print(balanced_parentheses("{[()]}"))
# Output: True


#17 Find all subarrays whose sum equals a target
def subarrays_with_sum(arr, target):
    prefix_map = {0: [-1]}
    prefix_sum = 0
    result = []

    for i, num in enumerate(arr):
        prefix_sum += num

        needed = prefix_sum - target

        if needed in prefix_map:
            for start in prefix_map[needed]:
                result.append(arr[start + 1:i + 1])

        prefix_map.setdefault(prefix_sum, []).append(i)

    return result

print(subarrays_with_sum([1, 2, 3, -2, 2], 3))
# Output: [[1, 2], [3], [3, -2, 2]]


#18 Merge overlapping intervals
def merge_intervals(intervals):
    if not intervals:
        return []

    intervals = sorted(intervals)
    result = [intervals[0][:]]

    for start, end in intervals[1:]:
        if start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])

    return result

print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
# Output: [[1, 6], [8, 10], [15, 18]]


#19 Search for an element in a rotated sorted array
def search_rotated(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid

        if arr[left] <= arr[mid]:
            if arr[left] <= target < arr[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if arr[mid] < target <= arr[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1

print(search_rotated([4, 5, 6, 7, 0, 1, 2], 0))
# Output: 4

