# Written by daniel rosman 211765565
import datetime

class Date:
    """A class representing a calendar date."""

    def __init__(self, day=None, month=None, year=None):
        """
        Init a Date object.
        If any value is none , it defaults to today's date.
        """
        today = datetime.date.today()
        self.day = day
        self.month = month
        self.year = year
        if day is None:
            self.day = today.day
        if month is None:
            self.month = today.month
        if year is None:
            self.year = today.year

    def __str__(self):
        """
        Return the date as a string in the format day/month/year.
        """
        return str(self.day) + "/" + str(self.month) + "/" + str(self.year)

class Temperature:
    """A class representing a temperature measurement with a date."""

    def __init__(self, value, day=None, month=None, year=None):
        """
        Init a Temperature object.
        value: The temperature value.
        day, month, year: The date of the measurement. If not given, defaults to today.
        """
        self.value = value
        self.date = Date(day, month, year)

    def __str__(self):
        """
        Return a format string of the temperature and date.
        Positive values are prefixed with '+', zero as '0.0°C', negative as is.
        """
        if self.value > 0:
            return "+" + str(self.value) + "°C:" + str(self.date)
        if self.value < 0:
            return str(self.value) + "°C:" + str(self.date)
        else:
            return "0.0°C:" + str(self.date)

    def compareTemp(self, other):
        """
        Compare this temperature to another.
        Return the string of the higher temperature.
        """
        if self.value > other.value:
            return self.__str__()
        if self.value == other.value:
            return self.__str__()
        else:
            return other

class Location:
    """A class representing a geographical location with temperature records."""

    def __init__(self, location):
        """
        Init a Location object with a name and empty list of temperatures.
        """
        self.location = location
        self.temps = []

    def addTemp(self, *temperatures):
        """
        Add one or more Temperature objects to this location.
        """
        for temp in temperatures:
            self.temps.append(temp)

    def printLocation(self):
        """
        Print the location name and all its temperatures in a single line.
        If no temperatures, print a message.
        """
        print(self.location)
        if len(self.temps) == 0:
            print("no temerature measurements available")
        else:
            print("  ".join(str(t) for t in self.temps))

    def getAverage(self):
        """
        Calculate and return the average temperature value.
        Returns None if there are no temperatures.
        """
        if len(self.temps) == 0:
            return None
        total = sum(t.value for t in self.temps)
        return total / len(self.temps)

    def getMaxTemp(self):
        """
        Return the Temperature object with the maximum value.
        Returns None if there are no temperatures.
        """
        if not self.temps:
            return None
        return max(self.temps, key=lambda t: t.value)

    def compareLocation(self, other):
        """
        Compare this location to another by average temperature.
        Return the location with the higher (or equal) average temperature.
        """
        my_avg = self.getAverage()
        other_avg = other.getAverage()
        if my_avg is None:
            return other
        if other_avg is None:
            return self
        return self if my_avg >= other_avg else other

if __name__ == '__main__':
    d1 = Date(1,2,2025)
    d2 = Date()
    print(d1,"-",d2)
    t1 = Temperature(-12,1,2,2025)
    t2 = Temperature(0)
    t3 = Temperature(32,20,8,2025)
    print(t1,",",t2,",",t3)
    print(t1.compareTemp(t3))
    loc1 = Location("London")
    loc1.printLocation()
    loc1.addTemp(Temperature(9), Temperature(7, 1, 12, 2025), Temperature(23, 21, 4, 2025),Temperature(16, 4, 5, 2025))
    loc1.printLocation()
    print(loc1.getAverage())
    print(loc1.getMaxTemp())
    loc2 = Location('Berlin')
    loc2.addTemp(Temperature(6), Temperature(28, 12, 4, 2025), Temperature(3, 1, 12, 2024),Temperature(-3, 2, 1, 2025))
    loc2.printLocation()
    print(loc2.getAverage())
    loc2.compareLocation(loc1).printLocation()
