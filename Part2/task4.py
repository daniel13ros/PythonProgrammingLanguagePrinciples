# Written by daniel rosman 211765565
import math
from math import gcd, atan2
from decimal import Decimal

def to_exponential(val):
    """
    Convert a float value to (base, exp) so that base is an integer and val = base * 10**exp.
    Normalizes val so that |base| is in [1, 10), then shifts decimal to make base integer.
    """
    if val == 0:
        return 0, 0
    exp = 0
    while abs(val) < 1:
        val *= 10
        exp -= 1
    while abs(val) >= 10:
        val /= 10
        exp += 1
    dec_val = Decimal(str(val))
    dec_places = -dec_val.as_tuple().exponent
    base = int(round(val * (10 ** dec_places)))
    exp -= dec_places
    return base, exp

class Rational:
    """
    Rational number: represents a fraction (numerator/denominator) in reduced form.
    """
    def __init__(self, num, denom):
        """
        Initialize Rational with numerator and denominator. Reduces to lowest terms.
        """
        if denom == 0:
            raise ValueError("denom cannot be 0")
        g = gcd(num, denom)
        self.num = num // g
        self.denom = denom // g

    def __str__(self):
        """Return a string representation of the Rational object."""
        return f"Rational({self.num}, {self.denom})"

    def value(self):
        """Return the decimal value of the rational number as float."""
        return self.num / self.denom

    def add(self, other):
        """
        Add this Rational to another object (Rational, Exponential, ComplexRI, ComplexMA).
        Returns a new object representing the sum.
        """
        if isinstance(other, Rational):
            numToReturn = self.num * other.denom + self.denom * other.num
            denomToReturn = self.denom * other.denom
            return Rational(numToReturn, denomToReturn)
        elif isinstance(other, Exponential):
            val = self.value() + other.value()
            base, exp = to_exponential(val)
            return Exponential(base, exp)
        elif isinstance(other, ComplexRI):
            return ComplexRI(self.value() + other.real, other.imag)
        elif isinstance(other, ComplexMA):
            c = other.value()
            return ComplexRI(self.value() + c.real, c.imag)
        else:
            raise TypeError('Unsupported add')

    def mul(self, other):
        """
        Multiply this Rational by another object (Rational, Exponential, ComplexRI, ComplexMA).
        Returns a new object representing the product.
        """
        if isinstance(other, Rational):
            numToReturn = self.num * other.num
            denomToReturn = self.denom * other.denom
            return Rational(numToReturn, denomToReturn)
        elif isinstance(other, Exponential):
            val = self.value() * other.value()
            base, exp = to_exponential(val)
            return Exponential(base, exp)
        elif isinstance(other, ComplexRI):
            return ComplexRI(self.value() * other.real, self.value() * other.imag)
        elif isinstance(other, ComplexMA):
            c = other.value()
            return ComplexRI(self.value() * c.real, self.value() * c.imag)
        else:
            raise TypeError('Unsupported mul')

class ComplexRI:
    """
    Complex number in rectangular (real, imaginary) form.
    """
    def __init__(self, real, imag):
        """
        Initialize with real and imaginary components.
        """
        self.real = real
        self.imag = imag

    def __str__(self):
        """Return string representation of the complex number."""
        return f"ComplexRI({self.real}, {self.imag})"

    def value(self):
        """Return the built-in complex value of this object."""
        return complex(self.real, self.imag)

    def add(self, other):
        """
        Add this ComplexRI to another number (ComplexRI, Rational, Exponential, ComplexMA).
        Returns a new ComplexRI object.
        """
        if isinstance(other, ComplexRI):
            return ComplexRI(self.real + other.real, self.imag + other.imag)
        elif isinstance(other, Rational) or isinstance(other, Exponential):
            return ComplexRI(self.real + other.value(), self.imag)
        elif isinstance(other, ComplexMA):
            c = other.value()
            return ComplexRI(self.real + c.real, self.imag + c.imag)
        else:
            raise TypeError('Unsupported add')

    def mul(self, other):
        """
        Multiply this ComplexRI by another number (ComplexRI, Rational, Exponential, ComplexMA).
        Returns a new ComplexRI object.
        """
        if isinstance(other, ComplexRI):
            a, b = self.real, self.imag
            c, d = other.real, other.imag
            return ComplexRI(a * c - b * d, a * d + b * c)
        elif isinstance(other, Rational) or isinstance(other, Exponential):
            return ComplexRI(self.real * other.value(), self.imag * other.value())
        elif isinstance(other, ComplexMA):
            c = other.value()
            prod = self.value() * c
            return ComplexRI(prod.real, prod.imag)
        else:
            raise TypeError('Unsupported mul')

class ComplexMA:
    """
    Complex number in polar form (magnitude, angle in radians).
    """
    def __init__(self, magnitude, angle):
        """
        Initialize with magnitude and angle (in radians).
        """
        self.magnitude = magnitude
        self.angle = angle

    def __str__(self):
        """Return string representation of the polar complex number."""
        return f"ComplexMA({self.magnitude}, {self.angle})"

    def value(self):
        """Return the built-in complex value (convert from polar to rectangular form)."""
        return complex(self.magnitude * math.cos(self.angle), self.magnitude * math.sin(self.angle))

    def add(self, other):
        """
        Add this ComplexMA to another number (ComplexMA, Rational, Exponential, ComplexRI).
        Returns a ComplexRI (rectangular) object representing the sum.
        """
        c = self.value()
        if isinstance(other, ComplexMA):
            c2 = other.value()
        else:
            c2 = other.value() if hasattr(other, 'value') else complex(other)
        res = c + c2
        return ComplexRI(res.real, res.imag)

    def mul(self, other):
        """
        Multiply this ComplexMA by another number (ComplexMA, ComplexRI, Rational, Exponential).
        Returns a new ComplexMA object (if possible) or ComplexRI.
        """
        if isinstance(other, ComplexMA):
            return ComplexMA(self.magnitude * other.magnitude, self.angle + other.angle)
        elif isinstance(other, ComplexRI):
            c1 = self.value() * other.value()
            mag = abs(c1)
            ang = atan2(c1.imag, c1.real)
            return ComplexMA(mag, ang)
        elif isinstance(other, Rational) or isinstance(other, Exponential):
            c1 = self.value() * other.value()
            mag = abs(c1)
            ang = atan2(c1.imag, c1.real)
            return ComplexMA(mag, ang)
        else:
            raise TypeError('Unsupported mul')

class Exponential:
    """
    Exponential number: represents a number as base * 10**exp.
    """
    def __init__(self, base, exp):
        """
        Initialize Exponential with integer base and exponent.
        """
        self.base = base
        self.exp = exp

    def __str__(self):
        """Return string representation of the exponential number."""
        return f"Exponential({self.base}, {self.exp})"

    def value(self):
        """Return the float value represented by this Exponential."""
        return self.base * (10 ** self.exp)

    def add(self, other):
        """
        Add this Exponential to another number (Exponential, Rational, ComplexRI, ComplexMA).
        Returns an Exponential or ComplexRI object.
        """
        if isinstance(other, Exponential):
            # If exponents match, add bases; else, convert to lowest exponent.
            if self.exp == other.exp:
                return Exponential(self.base + other.base, self.exp)
            else:
                if self.exp > other.exp:
                    new_base = self.base * (10 ** (self.exp - other.exp)) + other.base
                    return Exponential(new_base, other.exp)
                else:
                    new_base = self.base + other.base * (10 ** (other.exp - self.exp))
                    return Exponential(new_base, self.exp)
        elif isinstance(other, Rational):
            val = self.value() + other.value()
            base, exp = to_exponential(val)
            return Exponential(base, exp)
        elif isinstance(other, ComplexRI):
            return ComplexRI(self.value() + other.real, other.imag)
        elif isinstance(other, ComplexMA):
            c = other.value()
            return ComplexRI(self.value() + c.real, c.imag)
        else:
            raise TypeError('Unsupported add')

    def mul(self, other):
        """
        Multiply this Exponential by another number (Exponential, Rational, ComplexRI, ComplexMA).
        Returns Exponential, Rational, ComplexRI or ComplexMA object .
        """
        if isinstance(other, Exponential):
            return Exponential(self.base * other.base, self.exp + other.exp)
        elif isinstance(other, Rational):
            if self.exp >= 0:
                num = self.base * (10 ** self.exp) * other.num
                denom = other.denom
            else:
                num = self.base * other.num
                denom = other.denom * (10 ** -self.exp)
            g = gcd(int(num), int(denom))
            return Rational(int(num) // g, int(denom) // g)
        elif isinstance(other, ComplexRI):
            return ComplexRI(self.value() * other.real, self.value() * other.imag)
        elif isinstance(other, ComplexMA):
            c1 = self.value() * other.value()
            mag = abs(c1)
            ang = atan2(c1.imag, c1.real)
            return ComplexMA(mag, ang)
        else:
            raise TypeError('Unsupported mul')

def apply(opp, x, y):
    """
    Apply the operation opp ('add' or 'mul') between objects x and y.
    """
    match opp:
        case "add":
            return x.add(y)
        case "mul":
            return x.mul(y)
        case _:
            raise ValueError("Unknown operation")

if __name__ == '__main__':
    print(apply('add', Exponential(2, -4), Rational(3, 4)))         # Exponential(7502, -4)
    print(apply('add', Exponential(2, -4), ComplexRI(3, 4)))        # ComplexRI(3.0002, 4)
    print(apply('add', Exponential(2, -4), Exponential(3, -5)))     # Exponential(23, -5)
    print(apply('mul', Exponential(2, -4), Exponential(3, -5)))     # Exponential(6, -9)
    print(apply('mul', Exponential(2, -4), ComplexMA(10, 1)))       # ComplexMA(0.002, 1)
    print(apply('mul', Exponential(2, -4), Rational(1, 3)))         # Rational(1, 15000)
