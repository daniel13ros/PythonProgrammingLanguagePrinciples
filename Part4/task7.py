# Written by daniel rosman 211765565

from functools import reduce
from operator import mul

class Exp:
    """A call expression in Calculator."""
    def __init__(self, operator, operands):
        self.operator = operator
        self.operands = operands

    def __repr__(self):
        return f"Exp({repr(self.operator)}, {repr(self.operands)})"

    def __str__(self):
        operand_strs = ', '.join(map(str, self.operands))
        return f"{self.operator}({operand_strs})"

def calc_eval(exp):
    """Evaluate a Calculator expression."""
    if type(exp) in (int, float):
        return exp
    elif isinstance(exp, Exp):
        arguments = list(map(calc_eval, exp.operands))
        return calc_apply(exp.operator, arguments)
    else:
        raise TypeError("Unknown expression type")

def calc_apply(operator, args):
    """Apply the named operator to a list of args (add , sub , mul , div , compl)."""
    if operator in ('add', '+'):
        return sum(args)
    if operator in ('sub', '-'):
        if len(args) == 0:
            raise TypeError(f"{operator} requires at least 1 argument")
        if len(args) == 1:
            return -args[0]
        return args[0] - sum(args[1:])
    if operator in ('mul', '*'):
        return reduce(mul, args, 1)
    if operator in ('div', '/'):
        if len(args) != 2:
            raise TypeError(f"{operator} requires exactly 2 arguments")
        numer, denom = args
        return numer / denom
    if operator in ('compl','!'):
        num = args[0]
        if len(args)!=1:
            raise TypeError(f"{operator} must have 1 argument")
        if str(num).__contains__("."):
            raise TypeError(f"{num} is not <class int>")
        return int(''.join(str(9 - int(d)) for d in str(num)))
    raise TypeError(f"Unknown operator: {operator}")

def tokenize(line):
    """Convert a string into a list of tokens."""
    spaced = line.replace('(', ' ( ').replace(')', ' ) ').replace(',', ' , ')
    return spaced.split()

def binary_to_int(binary_number):
    """ Convert binary number to decimal number"""
    binary_str = binary_number[:-1]
    decimal_num = int(binary_str,2)
    return decimal_num

def oct_to_int(oct_number):
    """ Convert octal number to decimal number"""
    oct_str = oct_number[:-1]
    decimal_num = int(oct_str,8)
    return decimal_num
def hexa_to_int(hexa_number):
    """ Convert hexadecimal number to decimal number"""
    hexa_str = hexa_number[:-1]
    decimal_num = int(hexa_str, 16)
    return decimal_num
def analyze_token(token):
    """Convert token to int/float from other bases (binary , octal , hexadecimal)."""
    if token.lower().endswith('h'):
        try:
            return hexa_to_int(token)
        except ValueError:
            pass
    if token.lower().endswith('q'):
        try:
            return oct_to_int(token)
        except ValueError:
            pass
    if token.lower().endswith('b'):
        try:
            return binary_to_int(token)
        except ValueError:
            pass
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token

known_operators = ['add', 'sub', 'mul', 'div','compl', '+', '-', '*', '/' , '!']

def assert_non_empty(tokens):
    if len(tokens) == 0:
        raise SyntaxError("unexpected end of line")

def analyze(tokens):
    """Create a tree of nested lists from a sequence of tokens."""
    assert_non_empty(tokens)
    token = analyze_token(tokens.pop(0))
    if type(token) in (int, float):
        return token
    if token in known_operators:
        if len(tokens) == 0 or tokens.pop(0) != '(':
            raise SyntaxError(f"expected ( after {token}")
        return Exp(token, analyze_operands(tokens))
    else:
        raise SyntaxError(f"unexpected {token}")

def analyze_operands(tokens):
    """Analyze a sequence of comma-separated operands."""
    assert_non_empty(tokens)
    operands = []
    while tokens[0] != ')':
        if operands:
            if tokens.pop(0) != ',':
                raise SyntaxError("expected ,")
        operands.append(analyze(tokens))
        assert_non_empty(tokens)
    tokens.pop(0)
    return operands

def calc_parse(line):
    """Parse a line of calculator input and return an expression tree."""
    tokens = tokenize(line)
    expression_tree = analyze(tokens)
    if len(tokens) > 0:
        raise SyntaxError('Extra token(s): ' + ' '.join(tokens))
    return expression_tree

def read_eval_print_loop():
    """Run a read-eval-print loop for calculator."""
    while True:
        try:
            expression_tree = calc_parse(input('calc> '))
            print(calc_eval(expression_tree))
        except (SyntaxError, TypeError, ZeroDivisionError) as err:
            print(type(err).__name__ + ':', err)
        except (KeyboardInterrupt, EOFError):  # Ctrl+C or Ctrl+D
            print('Calculation completed.')
            return



if __name__ == "__main__":
    read_eval_print_loop()
