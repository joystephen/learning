import heapq
import math
from collections import Counter, deque, defaultdict
class FindMedian:
    def __init__(self):
        self.min_heap = []
        heapq.heapify(self.min_heap)
        self.max_heap = []
        heapq.heapify(self.max_heap)
    def addNum(self, value):
        #This function maintains both min-heap & max-heaps

        pass
    def findMedian(self):
        #Make this a O(1) operation - just retrieve median
        pass

obj = FindMedian()
obj.addNum(1)
obj.addNum(2)
obj.findMedian()
obj.addNum(3)
obj.findMedian()


A = [(2,3), (4,1), (22, 9), (6,7)]

B = sorted(A, key= lambda x:x[1])

print(B)

A = [1,2,-2,4,-4,1]

for i,val in enumerate(A):
    print(i, val)

def KthLargest(arr,k):
    min_heap = arr[:k]
    heapq.heapify(min_heap)

    for number in arr:
        if number > min_heap[0]:
            heapq.heappop(min_heap)
            heapq.heappush(min_heap, number)

    return min_heap[0]

arr = [3,2,1,5,6,4]

print("----------")
print(KthLargest(arr,2))

def kMostFrequent(array,k):
    freq_map = Counter(array)
    min_heap = []

    for num,freq in freq_map.items():
        heapq.heappush(min_heap, (freq, num))

        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return [num for freq, num in min_heap]

array = [1,1,1,2,2,3]
k = 2
print(kMostFrequent(array, k))

queue = deque()

queue.append('a')
queue.append('b')
queue.append('c')

print(queue[0])
print(queue.popleft())
print(list(queue))

# Reverse a queue

q = deque([1,2,3,4,5])

def question(q):
    stack = []
    while q:
        stack.append(q.popleft())
    while stack:
        q.append(stack.pop())
    return q

reverse_q = question(q)
print(list(reverse_q))

# list = [1,1,2,2,2,3,4,5,6]
# print(list.pop(3))
# print(list)

word = "as,cd,df,cg"
newArr = word.split(",")
newWord = ",".join(newArr)
print(newWord)

dict = {'a':1,'b':2,'c':3,'d':4,'e':5, 'f':6,'g':7, 'h':8}
print(dict.keys())

del dict['g']

print(dict.get('z',323))

for i,j in dict.items():
    print(i,j)

print(float('inf'))
print(float('-inf'))
print([i for i in range(17)])
dict = {i: i+1 for i in range(17)}


# Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.
# Implement the MinStack class:
# MinStack() initializes the stack object.
# void push(int val) pushes the element val onto the stack.
# void pop() removes the element on the top of the stack.
# int top() gets the top element of the stack.
# int getMin() retrieves the minimum element in the stack.
# You must implement a solution with O(1) time complexity for each function.

# Input
# ["MinStack","push","push","push","getMin","pop","top","getMin"]
# [[],[-2],[0],[-3],[],[],[],[]]
#
# Output
# [null,null,null,null,-3,null,0,-2]
print("--------------------------------------")
def bfs(graph, startnode):
        # Track the visited and unvisited nodes using queue
        seen, queue = set([startnode]), deque([startnode])
        # seen: A set to keep track of visited nodes
        # queue: A deque (double-ended queue) to store nodes that need to be processed in FIFO order
        while queue:
            vertex = queue.popleft() # Remove the first element from the queue
            print(vertex)  # Process the node (printing it)
            for node in graph[vertex]: # Iterate over adjacent nodes
                if node not in seen: # If node hasn't been visited
                    seen.add(node) # Mark it as visited
                    queue.append(node)

# The graph dictionary
adjacency = {
          "a" : set(["b","c"]),
          "b" : set(["a", "d"]),
          "c" : set(["a", "d"]),
          "d" : set(["e"]),
          "e" : set(["a"])
        }

bfs(adjacency, "a")
print("----------------")
def dfs(graph, vertex, visited=None):
    if visited is None:
        visited = set()
    visited.add(vertex)
    print(vertex)
    for node in graph[vertex] :
        if node not in visited:
            dfs(graph, node, visited)

graph = {
        '0': set(['1', '2']),
        '1': set(['0', '3', '4']),
        '2': set(['0', '4']),
        '3': set(['1', '4']),
        '4': set(['1', '2', '3'])}

dfs(graph, '0')

p = 5
q = [[1, 2],
     [4, 1],
     [2, 4],
     [3, 4],
     [5, 2],
     [1, 3]]

def graphTheory(A, B):
    graph = defaultdict(list)
    for i, j in B:
        graph[i].append(j)

    queue = deque([1])
    visited = set()
    visited.add(1)
    while queue:
        node = queue.popleft()
        if node == A:
            return 1

        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)

    return 0


def stepping_stone(A,B):
    result = []
    queue = deque(range(10))
    while queue :
        processing_num = queue.popleft()
        if A<= processing_num<= B:
            result.append(processing_num)

        if processing_num ==0 or processing_num >B:
            continue
        last_digit = processing_num % 10

        if last_digit >0:
            queue.append(processing_num *10 +(last_digit-1))
        if last_digit <9:
            queue.append(processing_num*10 + (last_digit+1))

    return result

print(stepping_stone(100,200))

arr = [1,2,3,4,5,6,7,8,9]

# Make a Binary tree from this - height diff of all sub-trees shouldn't be more than 1

# Given an N x M matrix A of non-negative integers representing the height of each unit cell in a continent, the "Blue lake"
#   touches the left and top edges of the matrix and the "Red lake" touches the right and bottom edges.
#
# Water can only flow in four directions (up, down, left, or right) from a cell to another one with height equal or lower.
#
# Find the number of cells from where water can flow to both the Blue and Red lake.

def lakes_problem(A):
    Y = len(A)
    X = len(A[0])
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def bfs(starting_points):
        queue = deque(starting_points)
        reachable = set(starting_points)

        while queue:
            x, y = queue.popleft()
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < X and 0 <= ny < Y and (nx, ny) not in reachable:
                    if A[nx][ny] >= A[x][y]:  # Water can flow from (nx, ny) to (x, y)
                        queue.append((nx, ny))
                        reachable.add((nx, ny))
        return reachable

    red_init = [(i,X-1) for i in range(Y)] + [(Y-1, j) for j in range(X)]
    blue_init = [(0, i) for i in range(X)] + [(j,0) for j in range(Y)]
    print(red_init, blue_init)

    red_answer = bfs(red_init)
    blue_answer = bfs(blue_init)

    return len(red_answer & blue_answer)

A = [
       [1, 2, 2, 3, 5],
       [3, 2, 3, 4, 4],
       [2, 4, 5, 3, 1],
       [6, 7, 1, 4, 5],
       [5, 1, 1, 2, 4]
     ]

print("-------------")
print(lakes_problem(A))
B = [
       [2, 2],
       [2, 2]
     ]

print(lakes_problem(B))


def levelOrder(A):
    if not A:
        return []

    queue = deque([(A, 0)])  # Queue stores (node, level)
    level_dict = {}

    while queue:
        node, level = queue.popleft()

        if level not in level_dict:
            level_dict[level] = []
        level_dict[level].append(node.val)

        if node.left:
            queue.append((node.left, level + 1))
        if node.right:
            queue.append((node.right, level + 1))

    answer = [level_dict[i] for i in sorted(level_dict)]
    return answer

def checkPath(A):
    N = len(A)
    M = len(A[0])

    directions = [(0,1),(1,0),(0,-1),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
    global_visited = set()

    def bfs(origin):
        queue = deque([origin])
        seen = {origin}

        while queue:
            x,y = queue.popleft()
            for dx,dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx< N and 0 <= ny< M and (nx,ny) not in seen:
                    if A[nx][ny] == 1:
                        queue.append((nx,ny))
                        seen.add((nx,ny))
                        global_visited.add((nx,ny))

        return len(seen)

    area = 0
    for i in range(N):
        for j in range(M):
            if A[i][j] == 1 and (i,j) not in global_visited:
                global_visited.add((i,j))
                area = max(area, bfs((i,j)))
    return area

A = [  [0, 0, 1, 1, 0],
        [1, 0, 1, 1, 0],
        [0, 1, 0, 0, 0],
        [0, 0, 0, 0, 1]
    ]

B = [  [1, 1, 1],
        [0, 0, 1]
    ]

print("ffs")
print(checkPath(A))
print(checkPath(B))

print("----------")

def solve(A,B,C):
    dict = {}
    for item in B:
        if item[0] not in dict:
            dict[item[0]] = []
        dict[item[0]].append(item[1])

    valid_paths = []
    def dfs(node, path):
        path.append(node)
        if node not in dict:
            valid_paths.append(path[:])
            return
        for item in dict[node]:
            dfs(item, path[:])

    dfs(1, [])

    count_valid_paths = 0
    for path in valid_paths:
        good_count = sum(A[node - 1] for node in path)  # Count good nodes
        if good_count <= C:
            count_valid_paths += 1

    return count_valid_paths


B = [[1,2],[1,5],[1,6],[2,3],[2,4]]
C = 1

# solve(23,B,C)


def solve(A, B):
    tree = defaultdict(list)
    for a,b in B:
        tree[a].append(b)

    def dfs(node, visited = None):
        if visited is None:
            visited = set()
        visited.add(node)

        for item in tree[node]:
            print(item, visited)
            if item in visited:
                return 1
            if item not in visited:
                dfs(item, visited)

    dfs(1, None)

    return 0

A = 5
B = [[1,2],[4,1],[3,4],[1,3],[2,4],[5,2]]
print(solve(A,B))


def fibsum(A):
    a = 1
    b = 1
    arr = [1]  # Fibonacci sequence starts with 1,1 for this problem

    while b <= A:  # Generate Fibonacci numbers up to A
        a, b = b, a + b
        arr.append(a)

    def bfs():
        queue = deque([(A, 0)])
        visited = set([A])

        while queue:
            num,steps = queue.popleft()

            for fib in arr:
                new_num = num - fib
                if new_num == 0:
                    return steps + 1
                if new_num > 0 and new_num not in visited:
                    queue.append((new_num, steps + 1))
                    visited.add(new_num)

        return -1
    return bfs()

print("-------------------")
print(fibsum(7))
print(fibsum(19))
A,B = "zzzyyy", "iiiiii"
stones = [2,7,4,1,8,1]
def lastStoneWeight(stones):
    if len(stones) ==1:
        return stones[0]
    while len(stones) > 2:
        new_stones = sorted(stones, reverse=True)
        stones = []
        stones = [abs(new_stones[0] - new_stones[1])] + new_stones[2:]
    return abs(stones[0]-stones[1])

print(lastStoneWeight(stones))


# def question(input):
#     dict = {}
#     length = 0
#     i = 0
#     store_max = 1
#     while (i < len(input)):
#         # print(input[i])
#         if input[i] not in dict:
#             dict[input[i]] = 0
#             length += 1
#             i += 1
#         else:
#             # print(length)
#             i += 1
#             store_max = max(store_max, length)
#             # print(store_max)
#             dict = {}
#             length = 0
#
#     return store_max
#
#
# print(question("pwwkewp"))

def primeNumbers(num):
    if num < 2:
        return []

    result_arr = []
    for i in range(2, num+1):
        is_Prime = True
        for j in range(2, int(math.sqrt(i)) + 1):
            if i%j ==0:
                is_Prime = False
                break
        if is_Prime:
            result_arr.append(i)

    return result_arr

print("answer is belwo")
print(primeNumbers(50))


def kthLargest(array, k):
    min_heap = arr[:k]
    heapq.heapify(min_heap)

    for num in array[k:]:
        if num > min_heap[0]:
            heapq.heappop(min_heap)
            heapq.heappush(min_heap, num)

    return min_heap[0]

def kClosest(array, k):
    max_heap = []
    for x,y in array:
        distance = -((x**2) + (y**2))
        heapq.heappush(max_heap, (distance,(x,y)))
        if len(max_heap) > k:
            heapq.heappop(max_heap)

    return [point for _, point in max_heap]


array = [5,7,6,1]
# array = [1,2,3,4,5]
def largest(array):
    min_heap = array[:2]
    heapq.heapify(min_heap)

    for item in array[2:]:
        if item > min_heap[0]:
            heapq.heappop(min_heap)
            heapq.heappush(min_heap, item)

    return min_heap[0]

print(largest(array))

input = "xaaabbcedef"

def answer_interview(input_string):
    dict_map={}
    for char in input_string:
        if char not in dict_map:
            dict_map[char] = 1
        else:
            dict_map[char] +=1

    for item in dict_map:
        if dict_map[item] == 1:
            return item

    return -1

print(answer_interview(input))

#
#
#
# # [2,3,6,7] 7
#
# def combinationSum(array, target):
#     def backtracking(start,target,path):
#         if target == 0:
#             result.append(path[:])
#             return
#         for i in range(start, len(array)):
#             if array[i] > target:
#                 break
#             path.append(array[i])
#             backtracking(i,target - array[i], path)
#             path.pop()
#
#     result = []
#     array.sort()
#     backtracking(0,target, [])
#     return result
#
# print(combinationSum([2,3,5], 7))
#
# def subsets(array):
#     def backtracking(start, path):
#         result.append(path[:])
#         for i in range(start, len(array)):
#             path.append(array[i])
#             backtracking(i+1, path)
#             path.pop()
#
#
#     result=[]
#     backtracking(0,[])
#     return result
#
# print(subsets([1,2,3, 4]))
#
# def threeSum(array):
#     result = []
#     array.sort()
#
#     for i in range(len(array)-2):
#         if i >0 and array[i] == array[i-1]:
#             continue
#         left = i+1
#         right = len(array)-1
#
#         while left<right:
#             current_sum = array[i] + array[left] + array[right]
#             if current_sum <0:
#                 left+=1
#             elif current_sum > 0:
#                 right -=1
#             else:
#                 result.append([array[i],array[left],array[right]])
#                 while left<right and array[left] == array[left+1]:
#                     left+=1
#                 while left<right and array[right] == array[right-1]:
#                     right-=1
#                 left+=1
#                 right-=1
#     return result
#
# print(threeSum([-1,0,1,2,-1,-4]))

# Design an algorithm that continuously processes an incoming data stream and, at any given time, returns the k-th smallest element.
# As new elements are added, your solution should efficiently update and retrieve the k-th smallest value without re-sorting the entire stream.
#
# Constraints:
# Continuous Stream: Elements arrive over time; you cannot assume that all data is available at once.
# Memory: Use O(k) additional memory.
# Time Complexity: Each insertion/update should be processed in O(log k) time.
# Dynamic k: The value of k is fixed at the start, but the algorithm must handle large streams where storing all elements isn’t feasible.

array,k =[1,2,4,5,6,7,8], 3
def max_heap(array,k):
    new_array=[]
    for i in array[:k]:
        new_array.append(-i)

    heapq.heapify(new_array)

    for item in array[k:]:
        if -item > new_array[0]:
            heapq.heappop(new_array)
            heapq.heappush(new_array,-item)

    return -new_array[0]

print(max_heap(array,k))



def binarySearch(arr, target):
    start, end = 0, len(arr)-1
    while start <= end:
        mid = (start + end)/2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            start = mid+1
        else:
            end = mid - 1
    return -1

class TreeNode:
    def __init__(self, value):
        self.left = None
        self.right = None
        self.value = value


def inOrderTransversal(root):
    if root:
        inOrderTransversal(root.left)
        print(root.value)
        inOrderTransversal(root.right)

def insertNode(root, node):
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

r = TreeNode(55)
insertNode(r, TreeNode(35))
insertNode(r, TreeNode(25))
insertNode(r, TreeNode(45))

inOrderTransversal(r)

arr = [(4,3), (-1,4),(2,6),(6,7)]
arr.sort(key=lambda x:x[1])
print(arr)

def combinationSum(array, target):
    def backtracking(start, target, path):
        if target == 0:
            result.append(path[:])
            return
        for i in range(start, len(array)):
            if array[i] > target:
                break
            path.append(array[i])
            backtracking(i+1, target-array[i], path)
            path.pop()
    result = []
    array.sort()
    backtracking(0, target, [])
    return result

print(combinationSum([2,3,6,7],7))
print(combinationSum([2,3,5],8))
print(combinationSum([2],1))


input_array = [1,2,3,4]

def subsets(array):
    result =[]

    def backtracking(start, path):
        result.append(path[:])
        for i in range(start,len(array)):
            path.append(array[i])
            backtracking(i+1,path)
            path.pop()

    backtracking(0,[])
    return result

print(subsets(input_array))


def threeSum(array):
    result = []
    array.sort()

    for i in range(len(array)-2):
        if i>0 and array[i] == array[i-1]:
            continue
        left = i+1
        right = len(array) -1

        while left< right:
            current_sum = array[i] + array[left] + array[right]

            if current_sum ==0:
                result.append([array[i], array[left],array[right]])

                while left < right and array[left] == array[left + 1]:
                    left += 1

                while left < right and array[right] == array[right - 1]:
                    right -= 1

                left += 1
                right -= 1

            elif current_sum < 0:
                left+=1

            elif current_sum >0:
                right-=1

    return result

print(threeSum([-1,0,1,2,-1,-4]))
#  [[-1,-1,2],[-1,0,1]]
print(threeSum([0,1,1]))

def romanToInt(input_str):
    dict_map = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }

    total = 0
    previous = 0
    for char in reversed(input_str):
        current = dict_map[char]
        if current >= previous:
            total += current
        else:
            total -= current
        previous = current
    return total
print(romanToInt("MCMXCIV"))
print(romanToInt("LXXIII"))


def intToRoman(num):
    array = [
        ("M", 1000), ("CM", 900),
        ("D", 500), ("CD", 400),
        ("C", 100), ("XC", 90),
        ("L", 50), ("XL", 40),
        ("X", 10), ("IX", 9),
        ("V", 5), ("IV", 4),
        ("I", 1)
    ]

    output_str= ""

    for symbol, value in array:
        while num >= value:
            output_str += symbol
            num -= value
    return output_str

print("-----------------------")

print(intToRoman(3749))   # Output: "MMMDCCXLIX"
print(intToRoman(58))     # Output: "LVIII"
print(intToRoman(1994))   # Output: "MCMXCIV"


dp = [[-1]*(9+1) for _ in range(9+1)]
print(dp)


for index, item in enumerate(["a","b","c"]):
    print(index,item)

from collections import deque

queue = deque()
queue.append('a')
queue.append('b')
queue.append('c')
queue.popleft()
print(list(queue))


# cost = 0 if weight == 0 else 5 if weight <= 1 else 10 if weight <= 5 else 20 if weight <= 20 else 50

def calculate_cost(wt):
    if wt ==0:
        return 0
    elif wt <=1:
        return 5
    elif wt<=5:
        return 10
    elif wt<=20:
        return 20
    else:
        return 50

#2 — Discount based on customer type
# discount = 0.3 if customer == "vip" else 0.2 if customer == "premium" else 0.1 if customer == "regular" else 0.05 if customer == "new" else 0

def calculate_discount(type):
    if type == "vip":
        return 0.3
    elif type == "premium":
        return 0.2
    elif type == "regular":
        return 0.1
    elif type == "new":
        return 0.05
    else:
        return 0

#3 — Temperature classification

# status = "Freezing" if temp <= 0 else "Cold" if temp <= 15 else "Warm" if temp <= 30 else "Hot" if temp <= 40 else "Extreme

def classify_temperature(degree):
    state = "Extreme"
    if degree <= 0:
        state = "Freezing"
    elif degree <= 15:
        state = "Cold"
    elif degree <=30:
        state = "Warm"
    elif degree <= 40:
        state = "Hot"

    return state

 #4 — Traffic light action

# action = "Go" if light == "green" else "Wait" if light == "yellow" else "Stop" if light == "red" else "Invalid"

def action(color):
    if color == "green":
        return "Go"
    elif color == "yellow":
        return "Wait"
    elif color == "red":
        return "Stop"
    else:
        return "Invalid"

#5 — Student performance
# performance = "Excellent" if marks >= 90 else "Very Good" if marks >= 80 else "Good" if marks >= 70 else "Average" if marks >= 60 else "Poor"

def classify_performance(marks):
    if marks >=90:
        return "Excellent"
    elif marks >=80:
        return "Very Good"
    elif marks >= 70:
        return "Good"
    elif marks >= 60:
        return "Average"
    else:
        return "Poor"

#6 — File extension detection
# file_type = "Image" if ext in ["jpg", "png", "gif"] else "Video" if ext in ["mp4", "avi", "mov"] else "Document" if ext in ["pdf", "docx", "txt"] else "Archive" if ext in ["zip", "rar", "tar"] else "Unknown"


given_name = "....Joy Stephen...."
print(given_name.strip("."))

first_dict = {
    "1": "One",
    "2": "Two",
    "3": "Three"
}

second_dict = {
    "4": "Four",
    "5": "Five",
    "6": "Six"
}

final_dict = {**first_dict, **second_dict}

print(final_dict.values())

nums = [1, 2, 3, 4]

print(nums.append(5))
print(nums[len(nums)-1])
print(nums.insert(1,34))
print(nums)
nums.sort()
print(nums)
print(nums.count(1))

numbers = [1,2,3,4,5,6,7,8,9,10]
print([i*i for i in numbers if i%2 == 1])
print([i+i for i in numbers if i%2 == 0])

first_list = [1,2,3]

copy_list = first_list
another_copy = first_list[:]
copy_list.append(4)
print(copy_list)
print(first_list)
print(another_copy)

student = {"name": "Joy", "age": 27, "marks": 95}

print(student["name"])

student["age"] = 28

print("marks" in student)

for item in student:
    print(item)

simple_string= "Hello"

print(simple_string.lower())

















