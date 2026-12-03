"""
Assessment 3.7: Sorting Algorithms
Sorts the letters of a full name using Insertion Sort.
"""

def clean_name(full_name):
    """Exclude name parts that contain symbols (e.g. 'B.') and join the rest."""
    valid_parts = [part for part in full_name.split() if part.isalpha()]
    return "".join(valid_parts).lower()


def build_unsorted_array(text):
    """Turn the text into an array of letters, discarding duplicate letters."""
    letters = []
    for ch in text:
        if ch not in letters:
            letters.append(ch)
    return letters


def insertion_sort(arr):
    """Insertion Sort: build a sorted list one element at a time."""
    result = arr[:]  # copy so the unsorted array stays unchanged
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


if __name__ == "__main__":
    full_name = input("Full name: ")
    cleaned = clean_name(full_name)
    unsorted_array = build_unsorted_array(cleaned)
    sorted_array = insertion_sort(unsorted_array)

    print("Full name      :", full_name)
    print("Cleaned name   :", cleaned)
    print("Unsorted array :", unsorted_array)
    print("Sorted array   :", sorted_array)