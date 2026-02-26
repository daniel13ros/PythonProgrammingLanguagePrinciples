# Written by daniel rosman 211765565
import datetime
def make_class(attributes, base_class=None):
    """
    Create a new 'class' dictionary with the given attributes and optional base class for inheritance.
    """
    def get_value(name):
        if name in attributes:
            return attributes[name]
        elif base_class is not None:
            return base_class['get'](name)
    def set_value(name, value):
        attributes[name] = value
    def new(*args):
        return init_instance(cls, *args)
    cls = {'get': get_value, 'set': set_value, 'new': new}
    return cls

def init_instance(cls, *args):
    """
    Create a new instance of a given class and initialize it with given arguments.
    """
    instance = {'class': cls}
    def get_value(name):
        if name in instance:
            return instance[name]
        value = cls['get'](name)
        if callable(value):
            return lambda *a, **kw: value(instance, *a, **kw)
        return value

    def set_value(name, value):
        instance[name] = value

    instance['get'] = get_value
    instance['set'] = set_value
    init = cls['get']('__init__')
    if init:
        init(instance, *args)
    return instance

def make_date_class():
    """
    Factory function to create a date 'class' with default to today's date if not specified.
    """
    def __init__(self, day=None, month=None, year=None):
        now = datetime.datetime.now()
        self['day'] = day if day is not None else now.day
        self['month'] = month if month is not None else now.month
        self['year'] = year if year is not None else now.year
    def str_method(self):
        return f"{self['day']:02d}/{self['month']:02d}/{self['year']}"
    return make_class({
        '__init__': __init__,
        'str': str_method
    })

def make_temperature_class():
    """
    Factory function to create a temperature 'class' that includes a value and a date.
    """
    def __init__(self, value, day=None, month=None, year=None):
        self['value'] = value
        self['date'] = make_date_class()['new'](day, month, year)
    def str_method(self):
        if self['value'] > 0:
            return f"+{self['value']}°C:{self['date']['get']('str')()}"
        if self['value'] < 0:
            return f"{self['value']}°C:{self['date']['get']('str')()}"
        else:
            return f"0.0°C:{self['date']['get']('str')()}"
    def getValue(self):
        return self['value']
    def getDate(self):
        return self['date']
    def compareTemp(self, other):
        return self if self['value'] >= other['get']('getValue')() else other
    return make_class({
        '__init__': __init__,
        'str': str_method,
        'getValue': getValue,
        'getDate': getDate,
        'compareTemp': compareTemp
    })

def make_location_class():
    """
    Factory function to create a location 'class' that stores a name and temperatures.
    """
    def __init__(self, name):
        self['name'] = name
        self['temperatures'] = []
    def printLocation(self):
        print(self['name'])
        if not self['temperatures']:
            print("no temperature measurements are available")
        else:
            print("  ".join(t['get']('str')() for t in self['temperatures']))
    def addTemp(self, *temps):
        self['temperatures'].extend(temps)
    def getAverage(self):
        if not self['temperatures']:
            return 0
        return sum(t['get']('getValue')() for t in self['temperatures']) / len(self['temperatures'])
    def getMaxTemp(self):
        if not self['temperatures']:
            return None
        return max(self['temperatures'], key=lambda t: t['get']('getValue')())
    def compareLocation(self,other):
        my_avg = self['get']('getAverage')()
        other_avg = other['get']('getAverage')()
        return self if my_avg >= other_avg else other
    def getPrintLocation(self):
        return self['name']
    return make_class({
        '__init__': __init__,
        'printLocation': printLocation,
        'addTemp': addTemp,
        'getAverage': getAverage,
        'getMaxTemp': getMaxTemp,
        'printLocation': printLocation,
        'compareLocation':compareLocation,
        'getPrintLocation': getPrintLocation
    })


if __name__ == '__main__':
    Date1 = make_date_class()
    Temperature1 = make_temperature_class()
    Location1 = make_location_class()

    d1 = Date1['new'](1, 2, 2025)
    d2 = Date1['new']()
    print(d1['get']('str')(), '-', d2['get']('str')())
    t1 = Temperature1['new'](-12, 1, 2, 2025)
    t2 = Temperature1['new'](0)
    t3 = Temperature1['new'](32, 20, 4, 2025)
    print(t1['get']('str')(), ',', t2['get']('str')(), ',', t3['get']('str')())
    print(t1['get']('compareTemp')(t3)['get']('str')())
    loc1 = Location1['new']('London')
    loc1['get']('printLocation')()
    loc1['get']('addTemp')(Temperature1['new'](9), Temperature1['new'](7, 1, 12, 2025),Temperature1['new'](23, 21, 4, 2025), Temperature1['new'](16, 4, 5, 2025))
    loc1['get']('printLocation')()
    print(loc1['get']('getAverage')())
    print(loc1['get']('getMaxTemp')()['get']('str')())
    loc2 = Location1['new']('Berlin')
    loc2['get']('addTemp')(Temperature1['new'](6), Temperature1['new'](28, 12, 5, 2025),Temperature1['new'](3, 1, 12, 2025), Temperature1['new'](-3, 2, 1, 2025))
    loc2['get']('printLocation')()
    print(loc2['get']('getAverage')())
    loc2['get']('compareLocation')(loc1)['get']('printLocation')()







