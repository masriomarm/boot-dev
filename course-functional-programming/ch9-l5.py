from enum import Enum


class DocFormat(Enum):
    PDF = 1
    TXT = 2
    MD = 3
    HTML = 4


# don't touch above this line

def convert_md_html(content):
    return "<h1>" + content[2:] + "</h1>"


def convert_txt_pdf(content):
    return "[PDF] " + content + " [PDF]"


def convert_html_md(content):
    replaced = content.replace('<h1>', '# ')
    replaced = replaced.replace('</h1>', '')
    return replaced


def convert_format(content, from_format, to_format):
    match (from_format, to_format):
        case (DocFormat.MD, DocFormat.HTML):
            return convert_md_html(content)
        case (DocFormat.TXT, DocFormat.PDF):
            return convert_txt_pdf(content)
        case (DocFormat.HTML, DocFormat.MD):
            return convert_html_md(content)
        case _:
            raise Exception("invalid type")
    pass
