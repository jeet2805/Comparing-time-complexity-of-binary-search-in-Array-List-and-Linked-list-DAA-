Title: Practical Performance Comparison of Binary Search in Array vs Linked List

This project presents a practical performance analysis of the Binary Search algorithm when applied to two different data structures: Array and Linked List. Although binary search has a theoretical time complexity of O(log n), its real-world performance heavily depends on the underlying data structure. This project experimentally demonstrates how data structure choice significantly impacts algorithm efficiency.

The implementation is fully terminal-based and menu-driven, designed using Python. Large sorted datasets of varying sizes (1000, 5000, 10000, and 50000 elements) are generated automatically. Binary search is then performed on both an array and a singly linked list using appropriate techniques, including the slow-fast pointer method to locate the middle node in the linked list.

Multiple performance metrics are measured and compared, including execution time, number of comparisons, number of node traversals, and step count. The results are displayed in well-formatted tables along with ASCII-based performance graphs, enabling easy visual comparison without using any graphical user interface.

Experimental results clearly show that binary search on arrays is significantly faster due to direct indexing and random access, while linked lists suffer from heavy traversal overhead. For a dataset of 50,000 elements, binary search on a linked list is observed to be more than 1000 times slower than on an array. This highlights the critical role of data structure selection in algorithm design and optimization.

This project serves as an excellent demonstration of practical complexity analysis, bridging the gap between theoretical concepts and real-world performance. It is particularly useful for academic learning, algorithm benchmarking, and understanding the real impact of data structure behavior on algorithm efficiency.

Technologies Used: Python
Core Concepts: Binary Search, Complexity Analysis, Data Structures, Performance Benchmarking
