# Worksheet 1.5: Rectangle Class

class Rectangle:
    """
    A rectangle, with a width and a height.
    """
    def __init__(self, width, height):
        """
        Creates a Rectangle, given values for width and height.
        """
        # Add code here to check type and value of provided width & height,
        # raising appropriate exceptions if necessary (see README.md)

        if not isinstance(width, (int)):
            raise TypeError("Width must be an integer")
        if width <= 0:
            raise ValueError("Width must be larger than 0")

        if not isinstance(height, (int)):
            raise TypeError("Height must be an integer")
        if height <= 0:
            raise ValueError("Height must be larger than 0")
        
        self.width = width
        self.height = height

    # Implement methods is_square(), area() & perimeter() here
    # (See README.md for details of what they should do)

    def is_square(self):
        """
        Returns:
            float: If the shape is square.
        """


        result = False
        if self.width == self.height:
            result = True
        return result

    def area(self):
        """
        Returns:
            integer: the total area.
        """

        return (self.height*self.width)

    def perimeter(self):
        """
        Returns:
            integer: the total perimeter.
        """
        return (self.width*2 + self.height*2)

