def power_set(input_set):
    all_subsets = [[]]

    if input_set:
        for element in input_set:
            subsets_with_element = []
            for subset in all_subsets:
                new_subset = subset.copy()
                new_subset.append(element)  
                subsets_with_element.append(new_subset)
            all_subsets.extend(subsets_with_element)
    return all_subsets
