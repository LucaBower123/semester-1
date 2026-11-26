# Worksheet 1.5: Person class

from datetime import date

class Person:
    """
    A Person, with a name and a date of birth.
    """

    # Write a constructor here to create and initialize name and
    # birth fields (see README.md for further details)

    def __init__(self, name, birth):
            """
            Creates a Rectangle, given values for width and height.
            """
            # Add code here to check type and value of provided width & height,
            # raising appropriate exceptions if necessary (see README.md)
    
            if not isinstance(name, (str)):
                raise TypeError("Name must be a string")
            if name == "":
                raise ValueError("Name must not be empty")
    
            if not isinstance(birth, (date)):
                raise TypeError("Birth must be a date")
            
            self.name = name
            self.birth = birth

    def initials(self):
        """
        Returns:
            string: Capital initials of the name.
        """
        return "".join(word[0].upper() for word in self.name.split())

    def is_birthday(self):

         """
        Returns:
            boolean: If its the persons birthday today.
        """


         today = date.today()

         if self.birth.month == today.month and self.birth.day == today.day:
            return True
         else:
            return False


