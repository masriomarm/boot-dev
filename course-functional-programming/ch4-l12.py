def list_files(parent_directory, current_filepath=""):
    file_paths = []

    for key, value in parent_directory.items():
        new_file_path = current_filepath + "/" + key

        if value is None:
            file_paths.append(new_file_path)
        else:
            file_paths.extend(list_files(value, new_file_path))

    return file_paths


def main():
    input = {
        "Documents": {
            "Proposal.docx": None,
            "Receipts": {
                "January": {
                    "receipt1.txt": None,
                    "receipt2.txt": None
                },
                "February": {
                    "receipt3.txt": None
                }
            }
        },
    }

    ret = list_files(input)
    print(ret)


main()
