def find_union(arr1, arr2):
    # Step 1: Glue both arrays together
    combined = arr1 + arr2

    # Step 2: Put them into a special box (set) that deletes twins/duplicates
    unique_items = set(combined)

    # Step 3: Turn it back into a normal list and give it back
    return list(unique_items)


# Let's test it out!
box1 = [1, 2, 3, 4]
box2 = [3, 4, 5, 6]

result = find_union(box1, box2)
print(result)  # Output will be: [1, 2, 3, 4, 5, 6] (order might look mixed, but they are all there!)