# Written by daniel rosman 211765565

from task4 import ComplexRI, ComplexMA, Exponential, Rational
import math


def coerce_apply(opp, x, y):
    """
        Perform an operation ('add' or 'mul') between two numeric objects (x, y),
        which can be of different types (Rational, Exponential, ComplexRI, ComplexMA).

        - If at least one operand is ComplexMA, the result is always ComplexMA.
        - Otherwise, if the operation is multiplication, the result is always ComplexMA.
        - Otherwise (addition), the result is always ComplexRI.
        Each operand is converted to the correct complex type using value() and the relevant constructor.

        Paramד:
            opp (str): Operation to perform ('add' or 'mul').
            x, y: The operands (instances of ComplexRI, ComplexMA, Exponential, or Rational).

        Returns:
            ComplexMA or ComplexRI: The result as the appropriate complex number type.
        """
    if isinstance(x, ComplexMA) or isinstance(y, ComplexMA):
        def to_ma(obj):
            """
            Convert an object to ComplexMA (polar complex form).
            """
            c = obj.value() if not isinstance(obj, ComplexMA) else obj.value()
            return ComplexMA(abs(c), math.atan2(getattr(c, 'imag', 0.0), getattr(c, 'real', c)))

        x_ma = to_ma(x)
        y_ma = to_ma(y)
        match opp:
            case 'add':
                return x_ma.add(y_ma)
            case 'mul':
                return x_ma.mul(y_ma)
            case _:
                raise ValueError("Unsupported operation")
    else:
        if opp == 'mul':
            def to_ma(obj):
                """
                Convert an object to ComplexMA (polar complex form).
                """
                c = obj.value()
                return ComplexMA(abs(c), math.atan2(getattr(c, 'imag', 0.0), getattr(c, 'real', c)))

            x_ma = to_ma(x)
            y_ma = to_ma(y)
            return x_ma.mul(y_ma)
        elif opp == 'add':
            def to_ri(obj):
                """
                Convert an object to ComplexRI (rectangular complex form).
                """
                c = obj.value()
                return ComplexRI(getattr(c, 'real', c), getattr(c, 'imag', 0.0))

            x_ri = to_ri(x)
            y_ri = to_ri(y)
            return x_ri.add(y_ri)
        else:
            raise ValueError("Unsupported operation")


if __name__ == '__main__':
    print(coerce_apply('add', Exponential(2, -4), Rational(3, 4)))  # ComplexRI( 0.7502, 0 )
    print(coerce_apply('add', Exponential(2, -4), ComplexRI(3, 4)))  # ComplexRI(3.0002, 4)
    print(coerce_apply('add', Exponential(2, -4), Exponential(3, -5)))  # ComplexRI( 0.00023, 0 )
    print(coerce_apply('mul', Exponential(2, -4), Exponential(3, -5)))  # ComplexMA( 6.000000000000001e-09, 0.0 )
    print(coerce_apply('mul', Exponential(2, -4), ComplexMA(10, 1)))  # ComplexMA( 0.002, 1 )
    print(coerce_apply('mul', Exponential(2, -4), ComplexRI(3, 4)))  # ComplexMA( 0.001, 0.9272952180016122 )
    print(coerce_apply('mul', Exponential(2, -4), Rational(1, 3)))  # ComplexMA( 6.666666666666667e-05, 0.0 )
