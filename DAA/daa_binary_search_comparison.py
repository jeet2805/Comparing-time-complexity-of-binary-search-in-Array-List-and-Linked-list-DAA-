import time
import random

# ---------------- Linked List Implementation ---------------- #

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_sorted(self, data):
        new_node = Node(data)
        if not self.head or self.head.data >= data:
            new_node.next = self.head
            self.head = new_node
            return

        current = self.head
        while current.next and current.next.data < data:
            current = current.next
        new_node.next = current.next
        current.next = new_node

# ---------------- Binary Search (Array) ---------------- #

def binary_search_array(arr, target):
    low = 0
    high = len(arr) - 1
    comparisons = 0
    steps = 0

    start = time.perf_counter()

    while low <= high:
        steps += 1
        mid = (low + high) // 2
        comparisons += 1

        if arr[mid] == target:
            end = time.perf_counter()
            return True, end-start, comparisons, steps

        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    end = time.perf_counter()
    return False, end-start, comparisons, steps

# ---------------- Binary Search (Linked List) ---------------- #

def get_middle(start, end, counters):
    slow = start
    fast = start

    while fast != end and fast.next != end:
        fast = fast.next.next
        slow = slow.next
        counters["traversals"] += 2

    return slow

def binary_search_linked_list(ll, target):
    start = ll.head
    end = None

    comparisons = 0
    steps = 0
    traversals = 0

    counters = {"traversals": 0}

    start_time = time.perf_counter()

    while start != end:
        steps += 1
        mid = get_middle(start, end, counters)
        comparisons += 1

        if not mid:
            break

        if mid.data == target:
            end_time = time.perf_counter()
            return True, end_time-start_time, comparisons, counters["traversals"], steps

        elif mid.data < target:
            start = mid.next
        else:
            end = mid

    end_time = time.perf_counter()
    return False, end_time-start_time, comparisons, counters["traversals"], steps

# ---------------- Utility Functions ---------------- #

def generate_data(size):
    data = sorted(random.sample(range(size*3), size))
    return data

def build_linked_list(data):
    ll = LinkedList()
    for x in data:
        ll.insert_sorted(x)
    return ll

def ascii_graph(title, data_dict):
    print(f"\n{title}")
    max_val = max(data_dict.values())
    scale = 40 / max_val if max_val != 0 else 1

    for k, v in data_dict.items():
        bars = "█" * int(v * scale)
        print(f"{str(k).ljust(7)} | {bars}")

# ---------------- Main Comparison Logic ---------------- #

def run_comparison():
    sizes = [1000, 5000, 10000, 50000]

    array_times = {}
    ll_times = {}

    print("\nRunning Comparison...\n")

    print("Size   | Array Time | LL Time | Arr Comp | LL Comp | LL Trav | Arr Steps | LL Steps")
    print("-"*95)

    for size in sizes:
        data = generate_data(size)
        target = random.choice(data)

        arr = data.copy()
        ll = build_linked_list(data)

        # Array Search
        _, arr_time, arr_comp, arr_steps = binary_search_array(arr, target)

        # Linked List Search
        _, ll_time, ll_comp, ll_trav, ll_steps = binary_search_linked_list(ll, target)

        array_times[size] = arr_time
        ll_times[size] = ll_time

        print(f"{str(size).ljust(6)} | {arr_time:.6f}  | {ll_time:.6f} |"
              f" {str(arr_comp).ljust(8)}| {str(ll_comp).ljust(8)}|"
              f" {str(ll_trav).ljust(8)}| {str(arr_steps).ljust(9)}| {ll_steps}")

    # ASCII Graphs
    ascii_graph("Array Binary Search Time", array_times)
    ascii_graph("Linked List Binary Search Time", ll_times)

    # Final Conclusion Line
    ratio = ll_times[50000]/array_times[50000]
    print("\nConclusion:")
    print(f"For size 50000, linked list binary search is nearly {int(ratio)}x slower than array.")


# ---------------- Menu ---------------- #

def menu():
    while True:
        print("\n========= DAA PROJECT MENU =========")
        print("1. Run Performance Comparison")
        print("2. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            run_comparison()
        elif choice == "2":
            print("Exiting Project...")
            break
        else:
            print("Invalid Choice")

# ---------------- Main ---------------- #

if __name__ == "__main__":
    menu()
