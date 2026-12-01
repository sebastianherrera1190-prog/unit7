"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS
POKEMON CARD MARKETPLACE AND INVESTMENT TRACKER
===========================================================

This program demonstrates two sorting algorithms using
a real-world Pokémon card marketplace example.

1. Bubble Sort:
   - Iterative sorting algorithm.
   - Compares adjacent values.
   - Swaps values when they are out of order.

2. Merge Sort:
   - Recursive sorting algorithm.
   - Divides lists into smaller halves.
   - Combines sorted halves into one list.

The application organizes Pokémon cards by:
- Current market price.
- Investment return percentage.

It also demonstrates multiple edge cases and
compares the efficiency of both algorithms.
===========================================================
"""


# ===========================================================
# BUBBLE SORT
# ===========================================================

def bubble_sort(lst, key):
    """
    Sorts Pokémon card records using Bubble Sort.

    Creates a copy of the original list.
    Compares adjacent cards using the selected key.
    Swaps cards when they are out of order.
    """

    cards = lst.copy()
    n = len(cards)

    # Compare neighboring cards.
    for i in range(n):

        swapped = False

        for j in range(0, n - i - 1):

            # Compare the selected card attribute.
            if cards[j][key] > cards[j + 1][key]:

                # Swap cards when they are out of order.
                cards[j], cards[j + 1] = cards[j + 1], cards[j]

                swapped = True

        # Stop early if no swaps were necessary.
        if not swapped:
            break

    return cards


# ===========================================================
# MERGE SORT
# ===========================================================

def merge_sort(lst, key):
    """
    Sorts Pokémon card records using Merge Sort.

    Recursively divides the list into smaller halves.
    Sorts each half and combines the results.
    """

    # A list with zero or one elements is already sorted.
    if len(lst) <= 1:
        return lst.copy()

    # Find the middle of the list.
    middle = len(lst) // 2

    # Divide the list into two halves.
    left_half = lst[:middle]
    right_half = lst[middle:]

    # Recursively sort both halves.
    left_sorted = merge_sort(left_half, key)
    right_sorted = merge_sort(right_half, key)

    # Merge the sorted halves.
    return merge(left_sorted, right_sorted, key)


# ===========================================================
# MERGE FUNCTION
# ===========================================================

def merge(left, right, key):
    """
    Combines two sorted lists of Pokémon cards.

    Compares the selected attribute and adds the
    smaller value to the result list.
    """

    result = []

    i = 0
    j = 0

    # Compare values while both lists contain cards.
    while i < len(left) and j < len(right):

        if left[i][key] <= right[j][key]:

            result.append(left[i])
            i += 1

        else:

            result.append(right[j])
            j += 1

    # Add any remaining cards.
    result.extend(left[i:])
    result.extend(right[j:])

    return result


# ===========================================================
# DISPLAY FUNCTION
# ===========================================================

def display_cards(cards):
    """
    Displays Pokémon cards in a formatted table.
    """

    print(f"{'CARD':<18} {'MARKET PRICE':<15} {'RETURN':<12}")
    print("-" * 48)

    for card in cards:

        print(
            f"{card['name']:<18} "
            f"${card['price']:<14.2f} "
            f"{card['return']:.1f}%"
        )


# ===========================================================
# DATASET TEST FUNCTION
# ===========================================================

def test_dataset(dataset, title, key):
    """
    Runs both sorting algorithms on the same dataset.

    Displays the original cards and both sorted results.
    """

    print("\n" + "=" * 55)
    print(title)
    print("=" * 55)

    print("\nORIGINAL DATASET:")
    display_cards(dataset)

    # Run Bubble Sort.
    bubble_result = bubble_sort(dataset, key)

    # Run Merge Sort.
    merge_result = merge_sort(dataset, key)

    print("\nBUBBLE SORT RESULT:")
    display_cards(bubble_result)

    print("\nMERGE SORT RESULT:")
    display_cards(merge_result)

    # Compare the results.
    if bubble_result == merge_result:
        print("\nRESULT: Both algorithms produced identical results.")
    else:
        print("\nRESULT: Sorting results do not match!")


# ===========================================================
# MAIN PROGRAM
# ===========================================================

def main():

    print("=" * 55)
    print("POKEMON CARD MARKETPLACE")
    print("SORTING ALGORITHMS: BUBBLE SORT VS. MERGE SORT")
    print("=" * 55)

    # -------------------------------------------------------
    # DATASET #1: SORT BY MARKET PRICE
    # -------------------------------------------------------

    # Each card contains its name, market price, and return.
    dataset1 = [

        {"name": "Pikachu", "price": 45.00, "return": 12.5},

        {"name": "Charizard", "price": 250.00, "return": 35.8},

        {"name": "Eevee", "price": 18.00, "return": 22.4},

        {"name": "Mewtwo", "price": 85.00, "return": 15.2},

        {"name": "Umbreon", "price": 175.00, "return": 42.6},

        {"name": "Snorlax", "price": 32.00, "return": 8.5},

        {"name": "Gengar", "price": 120.00, "return": 28.3},

        {"name": "Dragonite", "price": 95.00, "return": 19.7}

    ]

    test_dataset(
        dataset1,
        "DATASET #1: POKEMON CARDS SORTED BY MARKET PRICE",
        "price"
    )

    # -------------------------------------------------------
    # DATASET #2: SORT BY INVESTMENT RETURN
    # -------------------------------------------------------

    dataset2 = [

        {"name": "Bulbasaur", "price": 25.00, "return": 14.5},

        {"name": "Mew", "price": 135.00, "return": 38.2},

        {"name": "Squirtle", "price": 35.00, "return": 18.7},

        {"name": "Rayquaza", "price": 210.00, "return": 45.6},

        {"name": "Jolteon", "price": 65.00, "return": 21.3},

        {"name": "Gyarados", "price": 90.00, "return": 31.8},

        {"name": "Vaporeon", "price": 75.00, "return": 16.4},

        {"name": "Mewtwo", "price": 110.00, "return": 27.9}

    ]

    test_dataset(
        dataset2,
        "DATASET #2: POKEMON CARDS SORTED BY INVESTMENT RETURN",
        "return"
    )

    # -------------------------------------------------------
    # EDGE CASE TESTS
    # -------------------------------------------------------

    print("\n" + "=" * 55)
    print("EDGE CASE TESTS")
    print("=" * 55)

    # EDGE CASE 1: Empty Inventory

    empty_inventory = []

    print("\nEDGE CASE 1: EMPTY INVENTORY")

    print("Bubble Sort:", bubble_sort(empty_inventory, "price"))
    print("Merge Sort:", merge_sort(empty_inventory, "price"))

    print("Explanation: Both algorithms return an empty list.")

    # EDGE CASE 2: Already Sorted Inventory

    sorted_inventory = [

        {"name": "Eevee", "price": 18.00, "return": 10.0},
        {"name": "Pikachu", "price": 45.00, "return": 15.0},
        {"name": "Gengar", "price": 120.00, "return": 20.0},
        {"name": "Charizard", "price": 250.00, "return": 35.0}

    ]

    print("\nEDGE CASE 2: ALREADY SORTED INVENTORY")

    print("Bubble Sort:")
    display_cards(bubble_sort(sorted_inventory, "price"))

    print("Merge Sort:")
    display_cards(merge_sort(sorted_inventory, "price"))

    print("Explanation: Both algorithms preserve the existing order.")

    # EDGE CASE 3: Duplicate Prices

    duplicate_inventory = [

        {"name": "Pikachu", "price": 50.00, "return": 12.0},
        {"name": "Eevee", "price": 25.00, "return": 18.0},
        {"name": "Jolteon", "price": 50.00, "return": 22.0},
        {"name": "Snorlax", "price": 25.00, "return": 9.0}

    ]

    print("\nEDGE CASE 3: DUPLICATE CARD PRICES")

    print("Bubble Sort:")
    display_cards(bubble_sort(duplicate_inventory, "price"))

    print("Merge Sort:")
    display_cards(merge_sort(duplicate_inventory, "price"))

    print("Explanation: Both algorithms correctly handle cards with identical prices.")

    # EDGE CASE 4: Reverse-Sorted Inventory

    reverse_inventory = [

        {"name": "Charizard", "price": 250.00, "return": 35.0},
        {"name": "Umbreon", "price": 175.00, "return": 30.0},
        {"name": "Gengar", "price": 120.00, "return": 25.0},
        {"name": "Pikachu", "price": 45.00, "return": 15.0},
        {"name": "Eevee", "price": 18.00, "return": 10.0}

    ]

    print("\nEDGE CASE 4: REVERSE-SORTED INVENTORY")

    print("Bubble Sort:")
    display_cards(bubble_sort(reverse_inventory, "price"))

    print("Merge Sort:")
    display_cards(merge_sort(reverse_inventory, "price"))

    print("Explanation: Both algorithms rearrange the cards into ascending order.")

    # -------------------------------------------------------
    # ALGORITHM EFFICIENCY COMPARISON
    # -------------------------------------------------------

    print("\n" + "=" * 55)
    print("ALGORITHM EFFICIENCY COMPARISON")
    print("=" * 55)

    print("\nBUBBLE SORT")
    print("- Iterative sorting algorithm.")
    print("- Best case: O(n) with early stopping.")
    print("- Average case: O(n^2).")
    print("- Worst case: O(n^2).")
    print("- Works well for small or nearly sorted datasets.")

    print("\nMERGE SORT")
    print("- Recursive divide-and-conquer algorithm.")
    print("- Best case: O(n log n).")
    print("- Average case: O(n log n).")
    print("- Worst case: O(n log n).")
    print("- Requires additional memory: O(n).")
    print("- More efficient for larger datasets.")

    # -------------------------------------------------------
    # FINAL CONCLUSION
    # -------------------------------------------------------

    print("\n" + "=" * 55)
    print("FINAL CONCLUSION")
    print("=" * 55)

    print(
        "Both sorting algorithms successfully organized "
        "the Pokemon card marketplace."
    )

    print(
        "Bubble Sort is simple and works well with smaller "
        "inventories."
    )

    print(
        "Merge Sort is generally more efficient when "
        "organizing larger collections of cards."
    )

    print(
        "For a marketplace containing thousands of card "
        "listings, Merge Sort would be the better choice."
    )

    print("\nEND OF PROGRAM")
    print("=" * 55)


# Start the application.
if __name__ == "__main__":
    main()
