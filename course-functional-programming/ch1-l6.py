def get_median_font_size(font_sizes):
    sortedlist = sorted(font_sizes)
    length = len(sortedlist)

    med = None
    if length:
        even = (length % 2 == 0)
        mid = length // 2

        if even:
            med = min(sortedlist[mid], sortedlist[mid-1])
        else:
            med = sortedlist[mid]

    return med
