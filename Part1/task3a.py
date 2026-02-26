# Written by daniel rosman 211765565

def make_class1_a(name, attributes, base_class=None):
    """
       Create a new class dispatch dictionary with the given class name,
       attribute dictionary, and (optional) base_class for inheritance.

       Args:
           name (str): The class name.
           attributes (dict): Dictionary of class attributes/methods.
           base_class (dict or None): The base class (dispatch dictionary).

       Returns:
           dict: Dispatch dictionary representing the class.
       """
    attrs = dict(attributes)
    attrs['name'] = lambda: name

    def get_value(key):
        if key in attrs:
            return attrs[key]
        elif base_class is not None:
            return base_class['get'](key)

    def set_value(key, value):
        attrs[key] = value

    def new(*args):
        return init_instance(cls, *args)

    cls = {'get': get_value, 'set': set_value, 'new': new}
    return cls


def init_instance(cls, *args):
    """
        Create a new instance from a class dispatch dictionary and call __init__ if it exists.

        Args:
            cls (dict): The class (dispatch dictionary).
            *args: Arguments to pass to __init__.

        Returns:
            dict: The new instance dispatch dictionary.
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


def make_account_class_a():
    """
        Create the 'Account' class with interest = 0.05.
        """
    return make_class1_a('Account', {'interest': 0.05})


def make_save_account_class_a():
    """
       Create the 'SaveAccount' class, inheriting from Account, with its own __init__ and interest.
       """

    def init(self, owner):
        self['set']('owner', owner)
        self['set']('balance', 0)

    return make_class1_a('SaveAccount', {'__init__': init, 'interest': 0.03}, make_account_class_a())


if __name__ == '__main__':
    Account = make_account_class_a()
    SaveAccount = make_save_account_class_a()

    print(Account['get']('name')())  # 'Account'
    print(SaveAccount['get']('name')())  # 'SaveAccount'
