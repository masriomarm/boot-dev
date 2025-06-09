``` py
class Human:
    def sprint_right(self):
        if self.__stamina > 0:
            self.__use_sprint_stamina()
            self.move_right()
            self.move_right()
        else:
            self.__raise_if_cannot_sprint()

    def sprint_left(self):
        if self.__stamina > 0:
            self.__use_sprint_stamina()
            self.move_left()
            self.move_left()
        else:
            self.__raise_if_cannot_sprint()

    def sprint_up(self):
        if self.__stamina > 0:
            self.__use_sprint_stamina()
            self.move_up()
            self.move_up()
        else:
            self.__raise_if_cannot_sprint()

    def sprint_down(self):
        if self.__stamina > 0:
            self.__use_sprint_stamina()
            self.move_down()
            self.move_down()
        else:
            self.__raise_if_cannot_sprint()

    def __raise_if_cannot_sprint(self):
        raise Exception("not enough stamina to sprint")

    def __use_sprint_stamina(self):
        self.__stamina -= 1

    def sprint_dir(self, dir):
        if dir == 1:  # right
            move_func = self.move_right
        elif dir == 2:  # up
            move_func = self.move_up
        elif dir == 3:  # left
            move_func = self.move_left
        elif dir == 4:  # down
            move_func = self.move_down

        if self.__stamina > 0:
            self.__use_sprint_stamina()
            move_func()
            move_func()
        else:
            self.__raise_if_cannot_sprint()

    # don't touch below this line

    def move_right(self):
        self.__pos_x += self.__speed

    def move_left(self):
        self.__pos_x -= self.__speed

    def move_up(self):
        self.__pos_y += self.__speed

    def move_down(self):
        self.__pos_y -= self.__speed

    def get_position(self):
        return self.__pos_x, self.__pos_y

    def __init__(self, pos_x, pos_y, speed, stamina):
        self.__pos_x = pos_x
        self.__pos_y = pos_y
        self.__speed = speed
        self.__stamina = stamina
```
