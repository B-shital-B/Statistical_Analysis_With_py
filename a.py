def find_union(arr1, arr2):
    # Step 1: Turn our lists into special sets (to get rid of twins)
    set1 = set(arr1)
    set2 = set(arr2)

    # Step 2: Use the .union() function to combine them
    result_set = set1.union(set2)

    # Step 3: Turn it back into a normal list
    return list(result_set)


# Let's test it out!
box1 = [1, 2, 3, 4]
box2 = [3, 4, 5, 6]

result = find_union(box1, box2)
print(result)  # Output will combine both boxes without repeating numbers!