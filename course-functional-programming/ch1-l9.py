def format_line(line):
    stripped = line.strip()
    uppered = stripped.upper()
    noPeriod = uppered.replace('.', '')
    suffixed = noPeriod + "..."
    ret = suffixed
    return ret
