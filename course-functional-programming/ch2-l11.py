def restore_documents(originals, backups):
    docs = list(originals) + list(backups)
    mapped = list(map(str.upper, docs))
    filtered = list(filter(lambda name: not name.isdigit(), mapped))
    ret = set(filtered)

    return ret


def main():

    temp = ("test", "test2", "test3")

    templist = list(temp)
    templist.append("test4")
    templist.append("12345")

    mapped = list(map(str.upper, templist))
    print(mapped)

    filtered = filter(lambda name: not name.isdigit(), mapped)
    print(list(filtered))

    print(templist)

    originals = ('Mortgage', 'Marriage Certificate', 'Boot.dev Certificate')
    backups = ('VEHICLE TITLE', 'MORTGAGE')

    ret = restore_documents(originals, backups)
    print(ret)


main()
