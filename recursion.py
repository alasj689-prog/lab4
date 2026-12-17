menu = [
    "Home",
    ["Products", ["Laptops", "Phones"], "Services"],
    "About",
    ["Help", ["FAQ"]],
]

data = [3, 8, 15, 21, 34, 42, 57, 63]


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def count_items(menu):
    total = 0
    for item in menu:
        if isinstance(item, list):
            total += count_items(item)
        else:
            total += 1
    return total


def depth(menu):
    if not isinstance(menu, list) or len(menu) == 0:
        return 0
    sub_depths = [depth(item) for item in menu if isinstance(item, list)]
    return 1 + (max(sub_depths) if sub_depths else 0)


def binary_search(data, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    print(f"low={low}, high={high}, mid={mid}")
    if data[mid] == target:
        return mid
    if target < data[mid]:
        return binary_search(data, target, low, mid - 1)
    return binary_search(data, target, mid + 1, high)


if __name__ == "__main__":
    print("factorial(4):", factorial(4))
    print("count_items(menu):", count_items(menu))
    print("depth(menu):", depth(menu))

    print("\nSearching for 34:")
    print("Result:", binary_search(data, 34, 0, len(data) - 1))

    print("\nSearching for 40:")
    print("Result:", binary_search(data, 40, 0, len(data) - 1))