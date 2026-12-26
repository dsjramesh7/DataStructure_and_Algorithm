# Finding the largest Number
numbers = [10, 25, 5, 40, 15]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number:", largest)


# Reversing the list
numbers = [1, 2, 3, 4, 5]

reversed_numbers = []

for num in numbers:
    reversed_numbers.insert(0, num)

print(reversed_numbers)


# total sum 
numbers = [10, 20, 30, 40, 50]

total = 0

for num in numbers:
    total = total + num

print("Sum =", total)


# even odd find
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even = 0
odd = 0

for num in numbers:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even numbers:", even)
print("Odd numbers:", odd)


# prime numbers 
n = 7
if n < 2:
    print("Not Prime")
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")


# two sum
def two_sum(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return []

nums = [2, 7, 11, 15]
target = 9

print(two_sum(nums, target))


# Second largest unique number
def second_largest(nums):
    largest = float('-inf')
    second = float('-inf')

    for num in nums:
        if num > largest:
            second = largest
            largest = num
        elif largest > num > second:
            second = num

    if second == float('-inf'):
        return None

    return second

nums = [10, 5, 20, 8, 20, 15]

print(second_largest(nums))


# anagram
from collections import Counter

def is_anagram(s1, s2):
    return Counter(s1) == Counter(s2)

print(is_anagram("listen", "silent"))
print(is_anagram("hello", "world"))


# non-repeating character
from collections import Counter

def first_unique_char(s):
    frequency = Counter(s)

    for i, char in enumerate(s):
        if frequency[char] == 1:
            return i

    return -1

s = "aabbcdde"

print(first_unique_char(s))


# sum of subarray
def max_subarray(nums):
    current_sum = nums[0]
    max_sum = nums[0]

    for num in nums[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)

    return max_sum

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

print(max_subarray(nums))


# all zeros to the end
def move_zeros(nums):
    position = 0

    for i in range(len(nums)):
        if nums[i] != 0:
            nums[position], nums[i] = nums[i], nums[position]
            position += 1

    return nums

nums = [0, 1, 0, 3, 12]

print(move_zeros(nums))


# Longest Substring Without Repeating Characters
def longest_substring(s):
    last_seen = {}
    left = 0
    max_length = 0

    for right, char in enumerate(s):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1

        last_seen[char] = right
        max_length = max(max_length, right - left + 1)

    return max_length

s = "abcabcbb"

print(longest_substring(s))


# Binary Search
def binary_search(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

nums = [1, 3, 5, 7, 9, 11]

target = 7

print(binary_search(nums, target))


# Merge Two Sorted Arrays
def is_valid(s):
    stack = []
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in s:
        if char in '([{':
            stack.append(char)

        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False

    return len(stack) == 0

print(is_valid("({[]})"))
print(is_valid("([)]"))

def is_valid(s):
    stack = []
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in s:
        if char in '([{':
            stack.append(char)

        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False

    return len(stack) == 0

print(is_valid("({[]})"))
print(is_valid("([)]"))



# find the missing number:
def missing_number(nums):
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)

    return expected_sum - actual_sum
nums = [3, 0, 1]
print(missing_number(nums))


# Find the majority element
def majority_element(nums):
    candidate = None
    count = 0

    for num in nums:
        if count == 0:
            candidate = num

        if num == candidate:
            count += 1
        else:
            count -= 1

    return candidate

nums = [2, 2, 1, 1, 2, 2, 2]
print(majority_element(nums))


# Rotate an Array by K Positions
def rotate_array(nums, k):
    n = len(nums)

    if n == 0:
        return nums

    k = k % n

    nums[:] = nums[-k:] + nums[:-k] if k else nums

    return nums


nums = [1, 2, 3, 4, 5, 6, 7]

print(rotate_array(nums, 3))


# Rotate an Array by K Positions
def rotate_array(nums, k):
    n = len(nums)

    if n == 0:
        return nums

    k = k % n

    nums[:] = nums[-k:] + nums[:-k] if k else nums

    return nums


nums = [1, 2, 3, 4, 5, 6, 7]
print(rotate_array(nums, 3))


# Find the Top K Frequent Elements
from collections import Counter
def top_k_frequent(nums, k):
    frequency = Counter(nums)
    result = sorted(
        frequency,
        key=frequency.get,
        reverse=True
    )
    return result[:k]
nums = [1, 1, 1, 2, 2, 3]
print(top_k_frequent(nums, 2))


# Sort an Array Using Merge Sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


arr = [38, 27, 43, 3, 9, 82, 10]

print(merge_sort(arr))


# Merge sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


arr = [38, 27, 43, 3, 9, 82, 10]

print(merge_sort(arr))


# Climbing Stairs problem
def climb_stairs(n):
    if n <= 2:
        return n

    a, b = 1, 2

    for i in range(3, n + 1):
        a, b = b, a + b

    return b


print(climb_stairs(5))


# Find the maximum profit from the stock prices
def max_profit(prices):
    min_price = float('inf')
    max_profit = 0

    for price in prices:
        min_price = min(min_price, price)

        profit = price - min_price

        max_profit = max(max_profit, profit)

    return max_profit


prices = [7, 1, 5, 3, 6, 4]

print(max_profit(prices))


# Find the longest consecutive sequence
def longest_consecutive(nums):
    num_set = set(nums)
    longest = 0

    for num in num_set:
        if num - 1 not in num_set:
            current = num
            count = 1

            while current + 1 in num_set:
                current += 1
                count += 1

            longest = max(longest, count)

    return longest


nums = [100, 4, 200, 1, 3, 2]

print(longest_consecutive(nums))


# majority element
def majority_element(nums):
    candidate = None
    count = 0

    for num in nums:
        if count == 0:
            candidate = num

        if num == candidate:
            count += 1
        else:
            count -= 1

    return candidate


nums = [2, 2, 1, 1, 2, 2, 2]

print(majority_element(nums))


# Find the intersection of two arrays
def intersection(nums1, nums2):
    return list(set(nums1) & set(nums2))


nums1 = [1, 2, 2, 3, 4]
nums2 = [2, 3, 4, 5, 6]

print(intersection(nums1, nums2))


# Find the missing number
def missing_number(nums):
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)

    return expected_sum - actual_sum


nums = [3, 0, 1]
print(missing_number(nums))


# Longest increasing subsequence
def longest_increasing(nums):
    if not nums:
        return 0

    dp = [1] * len(nums)

    for i in range(len(nums)):
        for j in range(i):
            if nums[i] > nums[j]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)

nums = [10, 9, 2, 5, 3, 7, 101, 18]

print(longest_increasing(nums))


# binary reverse search traversal
from collections import deque

class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def level_order(root):
    if not root:
        return []

    queue = deque([root])
    result = []

    while queue:
        level = []

        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

        result.append(level)

    return result

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

print(level_order(root))


#coin change problem
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin:
                dp[i] = min(
                    dp[i],
                    dp[i - coin] + 1
                )

    return dp[amount] if dp[amount] != float('inf') else -1

coins = [1, 2, 5]
amount = 11

print(coin_change(coins, amount))

# Find the smallest missing positive integer in an unsorted array.
def first_missing_positive(nums):
    n = len(nums)

    for i in range(n):
        while 1 <= nums[i] <= n:
            correct = nums[i] - 1

            if nums[i] == nums[correct]:
                break

            nums[i], nums[correct] = nums[correct], nums[i]

    for i in range(n):
        if nums[i] != i + 1:
            return i + 1

    return n + 1


print(first_missing_positive([3, 4, -1, 1]))



# Lowest Common Ancestor of a Binary Tree
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def lowest_common_ancestor(root, p, q):
    if root is None or root == p or root == q:
        return root

    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    if left and right:
        return root

    return left if left else right


root = TreeNode(3)
root.left = TreeNode(5)
root.right = TreeNode(1)
root.left.left = TreeNode(6)
root.left.right = TreeNode(2)

p = root.left
q = root.right

answer = lowest_common_ancestor(root, p, q)

print(answer.val)


# House
def rob(nums):
    previous_two = 0
    previous_one = 0

    for money in nums:
        current = max(
            previous_one,
            previous_two + money
        )

        previous_two = previous_one
        previous_one = current

    return previous_one


print(rob([2, 7, 9, 3, 1])) 


# Course schedule
from collections import deque

def can_finish(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses

    for course, prerequisite in prerequisites:
        graph[prerequisite].append(course)
        indegree[course] += 1

    queue = deque(
        i for i in range(num_courses)
        if indegree[i] == 0
    )

    completed = 0

    while queue:
        course = queue.popleft()
        completed += 1

        for next_course in graph[course]:
            indegree[next_course] -= 1

            if indegree[next_course] == 0:
                queue.append(next_course)

    return completed == num_courses


print(can_finish(2, [[1, 0]]))
print(can_finish(2, [[1, 0], [0, 1]]))

# Detect a Cycle in a Linked List
def has_cycle(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False

# Two Sum - sorted array
def twoSum(nums, target):
    left = 0
    right = len(nums) - 1

    while left < right:
        total = nums[left] + nums[right]

        if total == target:
            return [left, right]

        elif total < target:
            left += 1

        else:
            right -= 1

    return []

print(twoSum([2, 7, 11, 15], 9))


# Maximum Subarray
def maxSubArray(nums):
    current_sum = nums[0]
    max_sum = nums[0]

    for i in range(1, len(nums)):
        current_sum = max(
            nums[i],
            current_sum + nums[i]
        )

        max_sum = max(max_sum, current_sum)

    return max_sum


print(maxSubArray(
    [-2, 1, -3, 4, -1, 2, 1, -5, 4]
))


# Two Sum II – Sorted Array
def twoSum(nums, target):
    left = 0
    right = len(nums) - 1

    while left < right:
        total = nums[left] + nums[right]

        if total == target:
            return [left, right]

        elif total < target:
            left += 1

        else:
            right -= 1

    return []

print(twoSum([2, 7, 11, 15], 9))


# Move Zeroes
def moveZeroes(nums):
    position = 0

    for i in range(len(nums)):
        if nums[i] != 0:
            nums[position], nums[i] = nums[i], nums[position]
            position += 1

    return nums


print(moveZeroes([0, 1, 0, 3, 12]))

# Coin Change 
def coinChange(coins, amount):
    dp = [float('inf')] * (amount + 1)

    dp[0] = 0

    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(
                dp[i],
                dp[i - coin] + 1
            )

    return dp[amount] if dp[amount] != float('inf') else -1


print(coinChange([1, 2, 5], 11))


#Num of islands
def numIslands(grid):
    rows = len(grid)
    cols = len(grid[0])
    count = 0

    def dfs(r, c):
        if (r < 0 or r >= rows or
            c < 0 or c >= cols or
            grid[r][c] == "0"):
            return

        grid[r][c] = "0"

        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                dfs(r, c)

    return count


grid = [
    ["1", "1", "0", "0"],
    ["1", "0", "0", "1"],
    ["0", "0", "1", "1"],
    ["0", "0", "0", "0"]
]

print(numIslands(grid))


# house
def rob(nums):
    prev1 = 0
    prev2 = 0

    for money in nums:
        current = max(
            prev1,
            prev2 + money
        )

        prev2 = prev1
        prev1 = current

    return prev1


print(rob([2, 7, 9, 3, 1]))

# Container with most water 
def maxArea(height):
    left = 0
    right = len(height) - 1
    max_water = 0

    while left < right:

        width = right - left

        current_area = min(
            height[left],
            height[right]
        ) * width

        max_water = max(max_water, current_area)

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_water


print(maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))


# Temperture
def dailyTemperatures(temperatures):
    result = [0] * len(temperatures)
    stack = []

    for i in range(len(temperatures)):

        while stack and temperatures[i] > temperatures[stack[-1]]:
            previous = stack.pop()
            result[previous] = i - previous

        stack.append(i)

    return result


print(dailyTemperatures(
    [73, 74, 75, 71, 69, 72, 76, 73]
))


#kth largest element in an array
import heapq

def findKthLargest(nums, k):
    min_heap = []

    for num in nums:
        heapq.heappush(min_heap, num)

        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return min_heap[0]


print(findKthLargest([3, 2, 1, 5, 6, 4], 2))

# sum 3
def threeSum(nums):
    nums.sort()
    result = []

    for i in range(len(nums)):

        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left = i + 1
        right = len(nums) - 1

        while left < right:
            total = nums[i] + nums[left] + nums[right]

            if total == 0:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1

                while left < right and nums[left] == nums[left - 1]:
                    left += 1

                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

            elif total < 0:
                left += 1

            else:
                right -= 1

    return result


print(threeSum([-1, 0, 1, 2, -1, -4]))

#Subarray Sum Equals K
def subarraySum(nums, k):
    count = 0
    current_sum = 0

    prefix = {0: 1}

    for num in nums:
        current_sum += num

        if current_sum - k in prefix:
            count += prefix[current_sum - k]

        prefix[current_sum] = prefix.get(current_sum, 0) + 1

    return count

print(subarraySum([1, 2, 3], 3))


# Rotate image
def rotate(matrix):
    n = len(matrix)

    # Transpose the matrix
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = (
                matrix[j][i], matrix[i][j]
            )

    # Reverse each row
    for row in matrix:
        row.reverse()

    return matrix


matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(rotate(matrix))


# set metrix zeros
def setZeroes(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    first_row_zero = any(
        matrix[0][j] == 0 for j in range(cols)
    )

    first_col_zero = any(
        matrix[i][0] == 0 for i in range(rows)
    )

    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][j] == 0:
                matrix[i][0] = 0
                matrix[0][j] = 0

    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0

    if first_row_zero:
        for j in range(cols):
            matrix[0][j] = 0

    if first_col_zero:
        for i in range(rows):
            matrix[i][0] = 0

    return matrix


matrix = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]

print(setZeroes(matrix))

# Find All Anagrams in a String
from collections import Counter

def findAnagrams(s, p):
    result = []

    k = len(p)

    if k > len(s):
        return result

    target = Counter(p)
    window = Counter(s[:k])

    if window == target:
        result.append(0)

    for i in range(k, len(s)):
        window[s[i]] += 1

        left_char = s[i - k]
        window[left_char] -= 1

        if window[left_char] == 0:
            del window[left_char]

        if window == target:
            result.append(i - k + 1)

    return result


print(findAnagrams("cbaebabacd", "abc"))


# minimum subarray.
def minSubArrayLen(target, nums):
    left = 0
    current_sum = 0
    min_length = float('inf')

    for right in range(len(nums)):
        current_sum += nums[right]

        while current_sum >= target:
            min_length = min(
                min_length,
                right - left + 1
            )

            current_sum -= nums[left]
            left += 1

    return 0 if min_length == float('inf') else min_length


print(minSubArrayLen(7, [2, 3, 1, 2, 4, 3]))

#jump games
def canJump(nums):
    max_reach = 0

    for i in range(len(nums)):

        if i > max_reach:
            return False

        max_reach = max(
            max_reach,
            i + nums[i]
        )

        if max_reach >= len(nums) - 1:
            return True

    return True


print(canJump([2, 3, 1, 1, 4]))

# Traversal
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def levelOrder(root):
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level = []

        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

        result.append(level)

    return result


root = TreeNode(3)
root.left = TreeNode(9)
root.right = TreeNode(20)
root.right.left = TreeNode(15)
root.right.right = TreeNode(7)

print(levelOrder(root))

#matrix
def setZeroes(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    first_row_zero = any(
        matrix[0][j] == 0 for j in range(cols)
    )

    first_col_zero = any(
        matrix[i][0] == 0 for i in range(rows)
    )

    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][j] == 0:
                matrix[i][0] = 0
                matrix[0][j] = 0

    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0

    if first_row_zero:
        for j in range(cols):
            matrix[0][j] = 0

    if first_col_zero:
        for i in range(rows):
            matrix[i][0] = 0

    return matrix


matrix = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]

print(setZeroes(matrix))

# unique paths
def uniquePaths(m, n):
    dp = [[1] * n for _ in range(m)]

    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = (
                dp[i - 1][j] +
                dp[i][j - 1]
            )

    return dp[m - 1][n - 1]


print(uniquePaths(3, 7))