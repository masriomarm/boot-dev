def create_markdown_image(alt_text: str):
    def add_url(url_str: str):
        def add_title(title_str=""):
            alt = "![" + alt_text + ']'

            url = url_str.replace('(', "%28").replace(')', "%29")
            title = title_str
            if title_str:
                title = ' "' + title_str + '"'
                url = url + title
            url = '(' + url + ')'
            return alt+url
        return add_title
    return add_url
