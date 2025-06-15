def file_type_getter(file_extension_tuples):

    ext_type = {}
    for tup in file_extension_tuples:
        for ext in tup[1]:
            ext_type[ext] = tup[0]

    def get_type(key): return ext_type.get(key, "Unknown")
    return get_type
