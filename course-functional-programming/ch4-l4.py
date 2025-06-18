def zipmap(keys: list, values: list):
    # zipped = zip(keys, values)
    # return dict(zipped)
    #
    if not len(keys) or not len(values):
        return {}
    else:
        current = {keys[0], values[0]}
        current.update(zipmap(keys[1:], values[1:]))
        return current


def main():
    keys = ["Avatar: The Last Airbender",
            "Avatar (in Papyrus font)", "The Last Airbender (Live Action)"]
    vals = [9.9, 6.1, 2.1]

    ret = zipmap(keys, vals)
    print(ret)


main()
