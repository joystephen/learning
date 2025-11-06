# Find the Kth Largest in this array
import heapq
from collections import Counter
arr = [3,1,67,45,44,23,24,21,19]

def KthLargest(arr,k):
    min_heap = arr[:k]
    heapq.heapify(min_heap)

    for item in arr[k:]:
        if item > min_heap[0]:
            heapq.heappop(min_heap)
            heapq.heappush(min_heap,item)
    return min_heap[0]

print(KthLargest(arr,9))

new_arr = [1,1,1,2,2,2,2,2,3,3,3,3,3,3,3,4,4]
new_obj = Counter(new_arr)
print(new_obj)
print(new_arr.count(3))
print(new_obj[3])
print(Counter("banana"))
print(Counter())

add = lambda x,y:x+y
multiply = lambda x,y:x*y
print(add(5,6))
print(multiply(5,6))
# lambda arguments: expression

random_action = lambda x,y,z: (x+y)*z

print(random_action(2,4,7))

nums = [1,2,3,4,5]
squared = list(map(lambda item: item**2,nums))
print(squared)

filtered_list = list(filter(lambda item: item%2==0, nums ))
print(filtered_list)

arr = [(1, 'apple'), (3, 'banana'), (2, 'cherry')]
arr.sort(key=lambda x: x[1])
print(arr)

words = ['apple', 'banana', 'kiwi']
sorted_words = sorted(words, key = lambda item: len(item))
print(sorted_words)

# Example 1: Sort list of tuples by second element (descending)
arr = [(1, 3), (2, 5), (4, 1)]
sorted_arr = sorted(arr, key = lambda x: x[1], reverse=True)
print(sorted_arr)

# Example 2: Sort dictionary by value
scores = {'a': 10, 'b': 5, 'c': 20}
sorted_items = sorted(scores.items(), key = lambda item: item[1],reverse=True)
print(sorted_items)

arr = [1, 1, 1, 2, 2, 3, 4, 4, 4, 4]

def answer(arr,k):
    freq_map = Counter(arr)
    # {1: 4,2:2,3:1,4:4 }
    min_heap = []

    for item, freq in freq_map.items():
        heapq.heappush(min_heap,(freq,item))
        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return [num for freq,num in min_heap]

print(answer(arr,3))


arr_1 = ["apple", "banana", "citrus", "bread"]
arr_2 = [1,2,3,4,5,6,7,8,9]
arr_3 = []

print([item for item in arr_1 if len(item)>5])
print(["even" if item%2==0 else "odd" for item in arr_2 ])

print("-----------------------------------------------------")
class Bird:
    def fly(self):
        print("Flying high in the sky!")

class Sparrow(Bird):
    pass  # inherits fly() — perfect!

class Crow(Bird):
    pass  # also flies — no problem

def make_it_fly(bird: Bird):
    bird.fly()

sparrow_instantitation = Sparrow()
crow_instantiation = Crow()
make_it_fly(sparrow_instantitation)  # Flying high in the sky!
make_it_fly(crow_instantiation)     # Flying high in the sky!

print("---------------------------------")
class Penguin(Bird):
    def fly(self):
        raise Exception("Penguins cant fly!")


make_it_fly(Penguin())

#Basically we put contracdictoy behavior in subclasses - The subclass Penguin is not behaving in such a way that it can be
# substituted for Bird() without introducing errors (or) unexpected behavior

The Bird() - promised that "All Birds can fly!"

but the sub_class Penguin broke that promise

The function make_it_fly worked well before but now it needs special rules about penguins -> So above stuff basically violated LSP







