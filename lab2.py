def sum_to_n(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return n + sum_to_n(n-1)
print(sum_to_n(5))
# Độ phức tạp: O(n)
# Hàm sum_to_n goi đệ quy n lần, mỗi lần gọi sẽ thực hiện một phép cộng -> độ phức tạp là O(n)
def power(n,k):
    if k == 0:
        return 1
    if n == 0:
        return 0
    return n * power(n, k-1)
print(power(2,3))
# Độ phức tạp: O(k)
# Hàm power gọi đệ quy k lần, mỗi lần gọi sẽ thực hiện một phép nhân -> độ phức tạp là O(k)
def reverse_string(s):
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]
print(reverse_string("hello"))
# Độ phức tạp: O(n)
# Hàm reverse_string gọi đệ quy n lần, mỗi lần gọi sẽ thực hiện một phép nối chuỗi -> độ phức tạp là O(n)
def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])
print(is_palindrome("racecar"))
# Độ phức tạp: O(n)
# Hàm is_palindrome gọi đệ quy n/2 lần, mỗi lần gọi sẽ thực hiện một phép so sánh -> độ phức tạp là O(n)
def fibonacci_naive(n):
    if n <= 0:
        return n
    return fibonacci_naive(n-1) + fibonacci_naive(n-2)
print(fibonacci_naive(10))
# Độ phức tạp: O(2^n)
# Hàm fibonacci_naive gọi đệ quy 2 lần cho mỗi n > 1, dẫn đến số lượng lời gọi tăng theo cấp số nhân -> độ phức tạp là O(2^n)
def fibonacci_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        memo[n]=n
        return memo[n]
    memo[n] = fibonacci_memo(n-1, memo) + fibonacci_memo(n-2, memo)
    return memo[n]
print(fibonacci_memo(10))
# Độ phức tạp: O(n)
# Hàm fibonacci_memo sử dụng memoization để lưu trữ kết quả của các lời gọi trước đó, do đó mỗi giá trị n chỉ được tính toán một lần -> độ phức tạp là O(n)
import time

start = time.time()
print(fibonacci_memo(30))
end = time.time()
print(f"Time taken: {end - start} seconds")
start = time.time()
print(fibonacci_naive(30))
end = time.time()
print(f"Time taken: {end - start} seconds")

def fibonacci_iterative(n):
    if n <= 0:
        return n
    prev = 0
    curr = 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr
print(fibonacci_iterative(10))
# Độ phức tạp: O(n)
# Hàm fibonacci_iterative sử dụng một vòng lặp để tính toán dãy Fibonacci->độ phức tạp là O(n)
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])
    return merge(left_half, right_half)
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
arr = [38, 27, 43, 3, 9, 82, 10]
sorted_arr = merge_sort(arr)
print(sorted_arr)
# Độ phức tạp: O(n log n)
# Hàm merge_sort chia mảng thành hai nửa và gọi đệ quy cho mỗi nửa, sau đó hợp nhất kết quả. Việc chia mảng mất O(1) thời gian, nhưng việc hợp nhất mất O(n) thời gian. Do đó, độ phức tạp tổng thể là O(n log n).
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)
arr = [38, 27, 43, 3, 9, 82, 10]
sorted_arr = quick_sort(arr)
print(sorted_arr)
# Độ phức tạp: O(n log n) trung bình, O(n^2) tệ nhất
# Hàm quick_sort chọn một phần tử làm pivot và phân tách mảng thành ba phần: các phần tử nhỏ hơn pivot, các phần tử bằng pivot, và các phần tử lớn hơn pivot. Việc phân tách mất O(n) thời gian, và việc gọi đệ quy cho mỗi phần mất O(log n) thời gian trung bình. Tuy nhiên, trong trường hợp tệ nhất (khi mảng đã được sắp xếp hoặc gần như sắp xếp), độ phức tạp có thể tăng lên O(n^2).
import random
arr_small = [random.randint(1, 100) for _ in range(100)]
arr_large = [random.randint(1, 100) for _ in range(5000)]

start = time.time()
sorted_small = merge_sort(arr_small.copy()) # hoặc quick_sort
time_small = time.time() - start
print(f"Thời gian sắp xếp 100 phần tử: {time_small:.20f}s")
start = time.time()
sorted_large = merge_sort(arr_large.copy())
time_large = time.time() - start
print(f"Thời gian sắp xếp 5000 phần tử: {time_large:.20f}s")

start = time.time()
sorted_builtin = sorted(arr_large)
time_builtin = time.time() - start
print(f"Thời gian Python sorted(): {time_builtin:.20f}s")