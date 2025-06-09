class Unit:
    def __init__(self, name, pos_x, pos_y):
        self.name = name
        self.pos_x = pos_x
        self.pos_y = pos_y

    def in_area(self, x_1, y_1, x_2, y_2):
        px = self.pos_x
        py = self.pos_y
        x1 = x_1
        x2 = x_2
        y1 = y_1
        y2 = y_2

        # if px and py are enclosed in x1,x2 and y1,y2
        return px >= x1 and x2 >= px and py >= y1 and y2 >= py


class Dragon(Unit):
    def __init__(self, name, pos_x, pos_y, fire_range):
        super().__init__(name, pos_x, pos_y)
        self.__fire_range = fire_range

    def breathe_fire(self, x, y, units):
        ret = []
        x1 = x - self.__fire_range
        y1 = y - self.__fire_range

        x2 = x + self.__fire_range
        y2 = y + self.__fire_range

        for unit in units:
            if unit.in_area(x1, y1, x2, y2):
                ret.append(unit)

        return ret
