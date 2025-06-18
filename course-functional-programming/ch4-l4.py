def zipmap(keys, values):
    zipped = zip(keys, values)
    return dict(zipped)


def main():
    keys = ["Avatar: The Last Airbender",
            "Avatar (in Papyrus font)", "The Last Airbender (Live Action)"]
    vals = [9.9, 6.1, 2.1]

    keys1 = []
    vals1 = []

    ret = zipmap(keys1, vals1)
    print(ret)


main()
