def unique_list(lst):
    result = []
    for item in lst:
        found = False
        for x in result:
            if x == item:
                found = True
                break
        if not found:
            result.append(item)
    return result

sample = [1, 2, 3, 3, 4, 4, 5, 3, 7, 5]
print("Sample List :", sample)
unique = unique_list(sample)
print("Unique List :", unique)
