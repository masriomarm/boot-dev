def args_logger(*args, **kwargs):
    list_in = []
    for idx, arg in enumerate(args):
        temp = f"{idx+1}. {arg}"
        list_in.append(temp)

    dict_in = []
    for key, val in kwargs.items():
        temp = f"* {key}: {val}"
        dict_in.append(temp)

    dict_in = sorted(dict_in)
    for item in list_in:
        print(item)
    for item in dict_in:
        print(item)
