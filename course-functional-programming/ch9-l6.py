from enum import Enum


class CSVExportStatus(Enum):
    PENDING = 1
    PROCESSING = 2
    SUCCESS = 3
    FAILURE = 4


def csv_pending(data):
    """
    PENDING: return a tuple with the string "Pending..." and the data converted from a list of lists of anything, to a list of lists of strings.
    Try to use nested map functions to convert the data items into strings.
    Remember to convert from a map object back into a list.
    """
    status = "Pending..."
    ret = list(map(lambda outer: list(
        map(lambda inner: str(inner), outer)), data))
    return (status, ret)


def csv_processing(data):
    """
    PROCESSING: return a tuple with the string "Processing..." and the data converted from a list of lists of strings into one string in CSV format.
    For each list of strings, combine the strings with join with commas inbetween to form a row.
    For each row string, combine the strings with join with newlines "\n" inbetween to form a table.
    """
    status = "Processing..."
    seperated = list(map(lambda row: ','.join(row), data))
    ret = '\n'.join(seperated)
    return (status, ret)


def csv_sucess(data):
    """
    SUCCESS: return a tuple with the string "Success!" and simply return the data as is.
    """
    status = "Success!"
    ret = data
    return (status, ret)


def csv_failure(data):
    """
    FAILURE: return a tuple with the string "Unknown error, retrying..." and the data after it has been prepared and processed into a CSV string, by combining the steps for Pending and Processing.
    """
    status = "Unknown error, retrying..."
    ret = csv_pending(data)
    ret = csv_processing(ret[1])
    ret = csv_sucess(ret[1])
    return (status, ret[1])


def get_csv_status(status, data):
    match status:
        case CSVExportStatus.PENDING:
            return csv_pending(data)
        case CSVExportStatus.PROCESSING:
            return csv_processing(data)
        case CSVExportStatus.SUCCESS:
            return csv_sucess(data)
        case CSVExportStatus.FAILURE:
            return csv_failure(data)
        case _:
            raise Exception("unknown export status")


# def main():
#     input = [['Customer ID', 'Billed', 'Paid'], [
#         '1', '100', '100'], ['2', '400', '99'], ['3', '50', '25']]
#     ret = list(map(lambda row: ','.join(row), input))
#     print(ret)


# main()
