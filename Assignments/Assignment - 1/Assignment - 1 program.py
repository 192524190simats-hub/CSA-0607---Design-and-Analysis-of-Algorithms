import math

SERVER_SPEED = 10**8

print("=" * 60)
print("       SHOPSPHERE - SCALABILITY AUDIT")
print("=" * 60)


# M1 - Duplicate Listing Detector
print("\n1. M1 - DUPLICATE LISTING DETECTOR")

products = [
    ("Laptop", "Seller1"),
    ("Mobile", "Seller2"),
    ("Laptop", "Seller1"),
    ("Tablet", "Seller3")
]

count = 0

for i in range(len(products) - 1):
    for j in range(i + 1, len(products)):
        count += 1
        if products[i] == products[j]:
            print("Duplicate Product:", products[j])

print("Total Comparisons:", count)
print("Time Complexity: O(n^2)")


# M2 - API Rate Limiter
print("\n2. M2 - API RATE LIMITER")

n = 1024
i = 1
audit_count = 0

while i < n:
    for j in range(i):
        audit_count += 1
    i *= 2

print("Input Size:", n)
print("Total Audit Operations:", audit_count)
print("Time Complexity: O(n)")


# M3 - Product Search
print("\n3. M3 - PRODUCT SEARCH")

def sequential_search(arr, key):
    comparisons = 0

    for i in range(len(arr)):
        comparisons += 1
        if arr[i] == key:
            return i, comparisons

    return -1, comparisons


def binary_search(arr, key):
    low = 0
    high = len(arr) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1

        if arr[mid] == key:
            return mid, comparisons
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1, comparisons


products = [10, 20, 30, 40, 50, 60, 70]
key = 50

s1, c1 = sequential_search(products, key)
s2, c2 = binary_search(products, key)

print("Sequential Search Position:", s1)
print("Sequential Comparisons:", c1)

print("Binary Search Position:", s2)
print("Binary Comparisons:", c2)

print("Sequential Search Complexity: O(n)")
print("Binary Search Complexity: O(log n)")


# M4 - Recommendation Engine
print("\n4. M4 - RECOMMENDATION ENGINE")

n = 1000000

current_operations = 2 * n**2 - n
redesigned_operations = n * math.log2(n) + n

print("Input Size:", n)

print("Current Design Operations:", current_operations)
print("Current Design Time:",
      current_operations / SERVER_SPEED, "seconds")

print("Redesigned Operations:", int(redesigned_operations))
print("Redesigned Design Time:",
      redesigned_operations / SERVER_SPEED, "seconds")

print("Current Complexity: O(n^2)")
print("Redesigned Complexity: O(n log n)")


# M5 - Sales Analytics Engine
print("\n5. M5 - SALES ANALYTICS ENGINE")

n = 1000000

log_n = math.log2(n)

operations = n * log_n * (log_n + 1) / 2 + n

running_time = operations / SERVER_SPEED

print("Input Size:", n)
print("Estimated Operations:", int(operations))
print("Estimated Running Time:", round(running_time, 2), "seconds")
print("Time Complexity: O(n log^2 n)")


# FINAL SCALABILITY SUMMARY
print("\n" + "=" * 60)
print("          FINAL SCALABILITY SUMMARY")
print("=" * 60)

print("M1 - Duplicate Detection: O(n^2)")
print("M2 - API Rate Limiter: O(n)")
print("M3 - Binary Search: O(log n)")
print("M4 - Current Design: O(n^2)")
print("M4 - Redesigned Design: O(n log n)")
print("M5 - Sales Analytics: O(n log^2 n)")

print("\nRecommendation:")
print("M1 and M4 require redesign for better scalability.")
print("M2, M3 and M5 meet the processing requirement.")

print("\nScalability Audit Completed Successfully!")
