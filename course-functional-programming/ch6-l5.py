def css_styles(initial_styles: dict):
    init = initial_styles.copy()

    def add_style(selector, property, value):
        sel = init.get(selector, {})
        sel[property] = value
        init[selector] = sel
        return init
    return add_style
