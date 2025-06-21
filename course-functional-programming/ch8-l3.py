def configure_plugin_decorator(func):
    def wrapper(*args):
        temp = dict(args)
        return func(**temp)
    return wrapper
