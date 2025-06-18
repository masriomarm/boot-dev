def get_date_componenets(date):
    comps = date.split('-')
    return comps


# easire to sort this format
def format_change_year_month_day(date):
    comps = get_date_componenets(date)
    ret = []
    ret.append(comps[2])  # add year
    ret.append(comps[0])  # add month
    ret.append(comps[1])  # add day

    return ret

# MONTH-DAY-YEAR


def sort_dates(dates):
    formatted = map(format_change_year_month_day, dates)
    zipped = list(zip(formatted, dates))
    sorted_zip = sorted(zipped, key=lambda zipped: zipped[0])
    ret = list(map(lambda zipped: zipped[1], sorted_zip))
    return ret


def main():
    ret = get_date_componenets('07-21-2023')
    print(ret)

    input = ['07-21-2023', '12-25-2022', '01-01-2023',
             '01-15-2023', '10-31-2023', '04-10-2023']

    ret = sort_dates(input)
    print(ret)


main()
