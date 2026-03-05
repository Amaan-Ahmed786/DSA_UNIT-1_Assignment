# Data Structures Unit 1 Assignment
# Name: AMAAN AHMED
# Roll No: 2501730305



# Stack ADT

class StackADT:

    def __init__(self):
        self.data = []

    def push(self, x):
        self.data.append(x)

    def pop(self):
        if len(self.data) == 0:
            return None
        return self.data.pop()

    def peek(self):
        if len(self.data) == 0:
            return None
        return self.data[-1]

    def is_empty(self):
        return len(self.data) == 0

    def size(self):
        return len(self.data)


# Factorial using recursion

def factorial(n):

    if n < 0:
        return "Invalid input"

    if n == 0 or n == 1:
        return 1

    return n * factorial(n-1)



# Fibonacci naive recursion
naive_calls = 0

def fib_naive(n):

    global naive_calls
    naive_calls += 1

    if n <= 1:
        return n

    return fib_naive(n-1) + fib_naive(n-2)



# Fibonacci with memoization

memo_calls = 0

def fib_memo(n, memo={}):

    global memo_calls
    memo_calls += 1

    if n in memo:
        return memo[n]

    if n <= 1:
        return n

    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)

    return memo[n]



# Tower of Hanoi

def hanoi(n, src, aux, dest, stack):

    if n == 1:
        move = "Move disk 1 from " + src + " to " + dest
        stack.push(move)
        return

    hanoi(n-1, src, dest, aux, stack)

    move = "Move disk " + str(n) + " from " + src + " to " + dest
    stack.push(move)

    hanoi(n-1, aux, src, dest, stack)



# Recursive Binary Search

def binary_search(arr, key, low, high):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid

    if key < arr[mid]:
        return binary_search(arr, key, low, mid-1)
    else:
        return binary_search(arr, key, mid+1, high)


# Main Function

def main():

    print("Factorial Test Cases")

    nums = [0,1,5,10]

    for n in nums:
        print("factorial(", n ,") =", factorial(n))


    print("\nFibonacci Test Cases")

    fib_nums = [5,10,20,30]

    for n in fib_nums:

        global naive_calls
        naive_calls = 0

        ans1 = fib_naive(n)

        print("Naive fib(",n,") =", ans1, "calls =", naive_calls)

        global memo_calls
        memo_calls = 0

        ans2 = fib_memo(n)

        print("Memo fib(",n,") =", ans2, "calls =", memo_calls)



    print("\nTower of Hanoi (n = 3)")

    stack = StackADT()

    hanoi(3,"A","B","C",stack)

    while not stack.is_empty():
        print(stack.pop())



    print("\nBinary Search Tests")

    arr = [1,3,5,7,9,11,13]

    tests = [7,1,13,2]

    for t in tests:
        res = binary_search(arr,t,0,len(arr)-1)
        print("search",t,"-> index",res)

    # empty array test
    print("empty array test ->", binary_search([],5,0,-1))


main()