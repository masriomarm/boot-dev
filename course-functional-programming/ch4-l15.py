def count_nested_levels(nested_documents, target_document_id, level=1):
    ret = -1
    for key, val in nested_documents.items():

        if key == target_document_id:
            return level
        else:
            ret = count_nested_levels(val, target_document_id, level + 1)
            if not ret == -1:
                break

    return ret


def main():
    input = {1: {2: {3: {}, 4: {5: {}}}, 6: {}, 7: {8: {9: {10: {}}}}}}
    id = 2
    ret = count_nested_levels(input, id)
    assert ret == 2

    input = {1: {2: {3: {}, 4: {5: {}}}, 6: {}, 7: {8: {9: {10: {}}}}}}
    id = 9
    ret = count_nested_levels(input, id)
    assert ret == 4

    input = {1: {2: {3: {}, 4: {5: {}}}, 6: {}, 7: {8: {9: {10: {}}}}}}
    id = 5
    ret = count_nested_levels(input, id)
    print(ret)


main()
