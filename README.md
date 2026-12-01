# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

While completing this assignment, I learned how two different sorting algorithms can accomplish the same task using very different approaches. I used a Pokémon card marketplace as my example, where the program sorts cards by market price and investment return. One of the biggest things I learned was how Merge Sort uses recursion to divide a list into smaller sections before combining them back together. Bubble Sort was easier for me to understand because it compares neighboring values and swaps them when they are out of order.

One challenge I encountered was understanding how the merge function works and how the smaller lists come back together in the correct order. I overcame this by breaking the process down and following how the values move through each step. I also tested empty lists, duplicate prices, and already sorted data to make sure both algorithms worked correctly.

When comparing the two, Bubble Sort is simpler and works reasonably well with smaller datasets, but its O(n²) average time complexity makes it inefficient for larger inventories. Merge Sort has an O(n log n) time complexity, making it a better choice for organizing thousands of Pokémon card listings, although it requires additional memory.
