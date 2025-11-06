# inorder -> left root->right : 1,2,3,9,11 13 17 25 57 90
# pre-order _> root left right: 11 2 1 9 3 13 57 25 17 90
# post order: left right root: 1,3,9,2,17,25,90,57,13,11
import heapq
import math
from collections import Counter, deque

class TreeNode:
    def __init__(self,value):
        self.left=None
        self.right = None
        self.value = value

def inorderTransversel(root):
    if root:
        inorderTransversel(root.left)
        print(root.value)
        inorderTransversel(root.right)

def insertNode(root,node):
    if root is None:
        root = node
    else:
        if root.value < node.value:
            if root.right is None:
                root.right = node
            else:
                insertNode(root.right,node)
        else:
            if root.left is None:
                root.left = node
            else:
                insertNode(root.left,node)

r = TreeNode(55)
# insertNode(r,TreeNode(35))
# insertNode(r,TreeNode(25))
# insertNode(r,TreeNode(45))

# inorderTransversel(r)

r = TreeNode(5)
r.left = TreeNode(4)
r.left.left = TreeNode(11)
r.left.left.left = TreeNode(7)
r.left.left.right = TreeNode(2)
r.right = TreeNode(8)
r.right.left = TreeNode(13)
r.right.right = TreeNode(4)
r.right.right.right = TreeNode(1)

# print(inorderTransversel(r))

def solve(A, B):
    if not A:
        return []
    if A.value == B:
        return [B]
    else:
        path = []
        return recursive(A, B, path)

def recursive(node, B, path):
    if node is None:
        return []
    path.append(node.value)
    if node.value == B:
        return path[:]

    left_path = recursive(node.left, B, path)
    if left_path:
        return left_path
    right_path = recursive(node.right, B, path)
    if right_path:
        return right_path
    path.pop()
    return []

# print(solve(r, 13))

def colorful(A):
    arr =[]
    while A > 1:
        arr.append(A%10)
        A = A//10
    return arr

# print(colorful(3245))

arr = [2,1,5,1,3,2]
# arr = [2,3,4,1,5]
# K= 2
K = 3
arr = [-2, -1, -5, -1, -3, -2]
K = 2

arr = [10, 20, 30, 40, 50]
K = 3

def window_sliding(arr,k):
    total = len(arr)
    if total < k:
        return None
    current_sum = sum(arr[:k])
    max_sum = current_sum
    for i in range(total-k):
        current_sum = current_sum - arr[i] + arr[i+k]
        max_sum = max(max_sum, current_sum)
    return max_sum

# print(window_sliding(arr,K))

def sliding_window(arr, S):
    start = 0
    window_sum = 0
    min_length = float('inf') # basically maximum number we can find in python

    for end in range(len(arr)):
        window_sum += arr[end]

        while window_sum >= S:
            min_length = min(min_length, end - start + 1)
            window_sum -= arr[start]
            start += 1

arr = [2,1,5,2,3,2]
S = 7

# print(sliding_window(arr, S))


def slide(arr,k):
    first = max(arr[:k])
    total = sum(arr[:k])
    answer_arr = [first]

    for i in range(sum(arr)-k):
        total = total - arr[i] + arr
        answer_arr.append()

# print(slide([10,5,2,7,8,7],3))

def sliding_string(str):
    start = 0
    max_length = 0
    dict = {}

    for end in range(len(str)):
        element = str[end]
        if element in dict and dict[element] >= start :
            start = dict[element] + 1

        dict[element] = end
        max_length = max(max_length, end - start + 1 )

    return max_length


# print(sliding_string(["a", "b", "c", "a"]))

def binarySearch(arr,target):
    start = 0
    end = len(arr) - 1

    while start <= end:
        mid = (start + end)//2
        if arr[mid] == target:
            return mid
        elif target > arr[mid]:
            start = mid + 1
        else:
            end = mid - 1
    return -1

print(binarySearch([1,2,3,4,5,6,7,8], 8))

print([i for i in range(17)])

dict = {i: i+1 for i in range(17)}

print([i for i in range(20)])

class BigObject:
    pass

obj1 = BigObject()

# print(type(obj1))

class PlayerCharacter:
    def __init__(self, name):
        self.name = name
        self.membership = True
    def run(self):
        print("run")

    @classmethod
    def add_things(cls, str1, str2):
        return cls(str1 + str2)

    def doSomething(num1, num2):
        return num1 - num2

player1 = PlayerCharacter("cindy")
print(player1)
print(player1.name)
print(player1.run())
print(player1.membership)
player1.name = "michael"

print(player1.name)


obj = PlayerCharacter.add_things("joy","ste")
print(obj.name)

newObj = PlayerCharacter.doSomething(23,19)
print(newObj)

class User():
    def sign_in(self):
        print("logged in")

class Wizard(User):
    pass

class Archer(User):
    pass

obj = Wizard()
print(obj.sign_in())

print(isinstance(obj, User))

def generateParentheses(n):
    result = []
    def bactrack(str, open_count, close_count):
        if len(str) == 2 * n:
            result.append(str)
            return

        if open_count < n:
            bactrack(str + '(', open_count+1, close_count)

        if close_count < open_count:
            bactrack(str + ')', open_count, close_count + 1)

    bactrack("",0,0)
    return result

# Example usage:
print(generateParentheses(3))

# "(([{({[]}[])[]}]))(" : False
# "(([{({[]}[])[]}]))": True
# "()[{}]": True
# ")": False
# "(": False
# "({[})": False
# "": True
# "([)]": False
# "((()))": True
# "({[()]})(": False
# "({[()]})}": False
# "({[()()]})": True
# "[({})]": True
# "({[]})": True
# "()": True

def checkParentheses(str):
    dict = {')': '(',']':'[','}':'{'}
    arr = []
    for item in str:
        if item in dict.values():
            arr.append(item)
        elif item in dict.keys():
            if not arr or arr[-1] != dict[item]:
                return False
            arr.pop()

    if len(arr) == 0:
        return True
    return False

print(checkParentheses("({[()]})]"))

my_list = [1,2,3]
your_list = [10,20,30]
def multiple_by_2(item):
    return item * 2
def only_odd(item):
    return item % 2 != 0

print(list(map(multiple_by_2, my_list)))
print(list(filter(only_odd, my_list)))
print(list(zip(my_list,your_list)))

print(list(map(lambda item:item*2, my_list)))

a = [(0,2),(4,3),(10,-1),(9,9)]
a.sort(key=lambda item:item[0])
print(a)

print([item*2 for item in range(0,100) if item % 2 ==0])

dict ={'a':5,'b':2}
print({key: value ** 3 for key, value in dict.items()})

def SimpleDynamic(arr):
    m, n = len(arr), len(arr[0])
    dp = [[[0] * 3 for _ in range(n)]for _ in range(m)]
    for item in range(3):
        dp[0][0][item] = arr[0][0]

    for i in range(0,m):
        for j in range(0,n):
            for k in range(3):
                if i == 0 and j == 0:
                    continue
                best_previous = -float('inf')
                if i>0:
                    best_previous = max(best_previous, dp[i-1][j][k])
                if j>0:
                    best_previous = max(best_previous, dp[i][j-1][k])

                if arr[i][j] >=0:
                    dp[i][j][k] = best_previous + arr[i][j]
                else: #All important
                    dp[i][j][k] = best_previous + arr[i][j] #Take the loss
                    if k>0: #or use power of k & avoid adding that negative number
                        dp[i][j][k] = best_previous

    return max(dp[m-1][n-1])

sample = [[4,3,1,0],[-2,1,4,5],[7,8,9,2],[2,3,-1,4]]
print(SimpleDynamic(sample))
#Can skip maximum 2 negative numbers in the path

def mergeIntervals(intervals):
    result = []
    intervals = sorted(intervals, key = lambda x:x[0])
    for item in intervals:
        if not result:
            result.append(item)
        elif result[-1][1] < item[0]:
            result.append(item)
        else:
            result[-1][1] = item[1]
    return result

intervals = [[2, 6], [8, 16],[1,3], [15, 18]]
print(mergeIntervals(intervals))

def length_of_longest_subtring(str):
    character_map = {}
    max_length = 0
    start = 0

    for end in range(len(str)):
        if str[end] in character_map and character_map[str[end]] >= start:
            start = character_map[str[end]] + 1

        character_map[str[end]] = end
        max_length = max(max_length, end - start +1)
        return max_length

# Problem: You are given a m x n grid where each cell can have one of three values:
# 0 representing an empty cell,
# 1 representing a fresh orange,
# 2 representing a rotten orange.
# Every minute, any fresh orange that is adjacent to a rotten orange becomes rotten.
# Return the minimum number of minutes that must elapse until no fresh orange can become rotten. If this is impossible, return -1.
# Example:
# Input: [[2,1,1],[1,1,0],[0,1,1]]
# Output: 4

print("-----------------------")

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def  insertNode(root, node):
    if root is None:
        root = node
    else:
        if root.value < node.value:
            if root.right is None:
                root.right = node
            else:
                insertNode(root.right, node)
        else:
            if root.left is None:
                root.left = node
            else:
                insertNode(root.left, node)

def inOrderTranversal(root):
    if root:
        inorderTransversel(root.left)
        print(root.value)
        inorderTransversel(root.right)
# root = [3, 1, 4, null, 2], k = 1

r = TreeNode(3)
insertNode(r,TreeNode(1))
insertNode(r, TreeNode(4))
# insertNode(r, TreeNode(None))
insertNode(r, TreeNode(2))

inOrderTranversal(r)

A = []
heapq.heappush(A,(3, 4))
heapq.heappush(A, (2,1))
heapq.heappush(A, (1,5))
heapq.heappush(A, (4,8))
heapq.heappush(A, (3,3))

print(A)
heapq.heappop(A)
print(A)

# 2. Top K Frequent Elements
# Problem: Given a non-empty array of integers, return the k most frequent elements.
# Example:
# Input: [1,1,1,2,2,3], k = 2
# Output: [1, 2]

# 5. Problem: Given an array of distinct integers candidates and a target integer target,
# return all unique combinations of candidates where the chosen numbers sum to target. You may reuse numbers in your combination.
# Example:
# Input: candidates = [2,3,6,7], target = 7
# Output: [[2, 2, 3], [7]]

# Without repeating -
def given(arr, B):
    def recursive(start, B, path):
        if B==0:
            result.append(path[:])
            return

        for i in range(start, len(arr)):
            if arr[i]> B:
                continue

            path.append(arr[i])
            recursive(i+1, B-arr[i], path)
            path.pop()

    result = []
    recursive(0, B, [])
    return result

arr, B = [10,1,2,7,6,1,5], 8
print(given(arr, B))

# 6. Find Minimum in Rotated Sorted Array
# Problem: Suppose an array of length n sorted in ascending order is rotated between 1 and n times. Write a function to find the minimum element.
# Example:
# Input: [3,4,5,1,2]
# Output: 1

# 4. Find All Anagrams in a String
# Problem: Given a string s and a string p, find all the start indices of p's anagrams in s.
# Example:
# Input: "cbaebabacd", "abc"
# Output: [0, 6] (The substring starting at index 0 is "cba", and the substring starting at index 6 is "bac".)


def queueProblem(Arr):
    queue = deque()
    for item in Arr:
        queue.append(item)

    for _ in range(len(Arr)-1):
        a = queue.popleft()
        print(queue, a)
        queue.append(a)
        print(queue)

    print(queue)

sample = [1, 2, 3, 4, 5]
print(queueProblem(sample))


def buildingBrackets(n):
    result = []
    def backtrack(open_count, closed_count, word):
        if len(word) == 2*n:
            result.append(word)
            return
        if open_count < n:
            backtrack(open_count+1, closed_count, word +"(")
        if closed_count < open_count:
            backtrack(open_count, closed_count + 1, word +")")
    backtrack(0,0,"")
    return result

print(buildingBrackets(3))


def lengthLongestSubsequence(A,B):
    m = len(A)
    n = len(B)
    dp = [[-1] * (n+1) for _ in range(m+1)]

    for i in range(m+1):
        for j in range(n+1):
            if i== 0 or j ==0:
                dp[i][j] = 0
            elif A[i-1] == B[j-1]:
                dp[i][j] = 1 + dp[i-1][j-1]
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]

A = "abbcdgf"
B = "bbadcgf"

print(lengthLongestSubsequence(A,B))


def knapsack(A,B,C):
    n = len(A)
    dp = [[0]*(C+1) for _ in range(n+1)]

    for i in range(1, n+1):
        for j in range(C+1):
            if B[i-1] <= j:
                dp[i][j] = max(A[i-1] + dp[i-1][j - B[i-1]], dp[i-1][j]) # Either exclude or include - max of it
            else:
                dp[i][j] = dp[i-1][j] # Just exclude it

    return dp[n][C]

A = [60, 100, 120]
B = [10, 20, 30]
C = 50

print(knapsack(A,B,C))


