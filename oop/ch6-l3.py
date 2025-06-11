class Rectangle:
    def overlaps(self, rect):
        """
       Checks if two rectangles overlap.

       Args:
         rect1: A tuple representing the first rectangle (x1, y1, x2, y2).
         rect2: A tuple representing the second rectangle (x3, y3, x4, y4).

       Returns:
         True if the rectangles overlap, False otherwise.
       """
       # Unpack rectangle coordinates for clarity
        x1, y1, x2, y2 = rect.__x1, rect.__y1, rect.__x2, rect.__y2
        x3, y3, x4, y4 = self.__x1, self.__y1, self.__x2, self.__y2

        # Check for non-overlapping conditions
        if x1 >= x4 or x3 >= x2:
            return False
            if y1 >= y4 or y3 >= y2:
                return False

        return True

    # don't touch below this line

    def __init__(self, x1, y1, x2, y2):
        self.__x1 = x1
        self.__y1 = y1
        self.__x2 = x2
        self.__y2 = y2

    def get_left_x(self):
        if self.__x1 < self.__x2:
            return self.__x1
        return self.__x2

    def get_right_x(self):
        if self.__x1 > self.__x2:
            return self.__x1
        return self.__x2

    def get_top_y(self):
        if self.__y1 > self.__y2:
            return self.__y1
        return self.__y2

    def get_bottom_y(self):
        if self.__y1 < self.__y2:
            return self.__y1
        return self.__y2

    def __repr__(self):
        return f"Rectangle({self.__x1}, {self.__y1}, {self.__x2}, {self.__y2})"
