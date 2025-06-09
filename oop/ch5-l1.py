class Human:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name


# don't touch above this line


class Archer(Human):
    def __init__(self, name, num_arrows):
        super().__init__(name)
        self.num_arrows = num_arrows

    def get_num_arrows(self):
        return self.num_arrows
