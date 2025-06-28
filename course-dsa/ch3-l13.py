def count_names(list_of_lists, target_name):
    count = 0
    for outer in list_of_lists:
        for inner in outer:
            if inner == target_name:
                count += 1
    return count
