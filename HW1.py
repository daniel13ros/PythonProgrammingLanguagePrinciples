#  ------------------------------------
# | Written by Daniel Rosman 211765565 |
#  ------------------------------------

# Task 1
def hollow_pyramid(n):
    """
    Prints a hollow pyramid of height 'n'.
    The pyramid is centered and consists of '*' characters.
    The first and last rows are fully filled, while the middle rows contain spaces.
    """
    for i in range(1, n + 1):
        space = " " * (n - i)
        if i == 1 or i == n:
            star = "*" * (2 * i - 1)
        else:
            star = "*" + " " * (2 * i - 3) + "*"
        print(space + star)


# Task 2
def geometric_progression(a, q, n):
    """
    Prints the first 'n' terms of a geometric progression.
    The first term is 'a', and each subsequent term is obtained by multiplying the previous term by 'q'.
    """
    print(a, end=" ")
    for i in range(1, n):
        a = a * q
        print(a, end=" ")
    print()


# Task 3
def removeDigit(number, n):
    """
    Removes all occurrences of a specific digit from a given number.
    The function processes each digit of the number, keeping only the digits that are not equal to 'n'.
    It returns the resulting number after removal of all occurrences of the specified digit.
    If no digits remain, it returns 0.
    """
    result = 0
    power = 1
    flag = False
    if number < 0:
        flag = True
    number = abs(number)
    while number > 0:
        digit = number % 10
        if digit != n:
            result += digit * power
            power *= 10
        number //= 10

    if result == 0:
        return 0
    return result if not flag else -result


# Task 4
def primeDigitProduct(n):
    """
    Computes the product of all prime digits in a given number.
    The function iterates through each digit of the number, checking if it is a prime digit.
    If a prime digit is found, it multiplies it to the running product.
    If no prime digits are found, the function returns 0.
    """
    primes = [2, 3, 5, 7]
    product = 1
    has_prime = False
    while n > 0:
        digit = n % 10
        if digit in primes:
            product *= digit
            has_prime = True
        n //= 10
    return product if has_prime else 0


# Task 5
def luckyNumber(n):
    """
    Checks if a six-digit number is a lucky number.
    The function splits the number into two parts: the first three digits and the last three digits.
    It then calculates the product of the first three digits and the sum of the last three digits.
    If the product equals the sum, the function returns True; otherwise, it returns False.
    """
    first_three = n // 1000
    last_three = n % 1000
    product = (first_three // 100) * ((first_three // 10) % 10) * (first_three % 10)
    sum_digits = (last_three // 100) + ((last_three // 10) % 10) + (last_three % 10)
    return product == sum_digits


# Task 6
def oddDigitsOnly(n):
    """
    Extracts and returns a new number that contains only the odd digits of 'n'.
    If 'n' is negative, the result is also negative.
    The function processes each digit recursively, adding it to the result if it's odd.
    If no odd digits are found, it returns 0.
    """
    is_negative = n < 0
    n = abs(n)
    if n == 0:
        return 0

    digit = n % 10
    rest = oddDigitsOnly(n // 10)
    if digit % 2 != 0:
        result = rest * 10 + digit
    else:
        result = rest

    return -result if is_negative else result


# Task 7
def fibonacciTriangle(n):
    """
    Prints a Fibonacci triangle of height 'n'.
    Each row contains Fibonacci numbers starting from the first term.
    The number of terms in each row increases as the rows go down.
    """
    index = 0
    for i in range(1, n + 1):
        for j in range(i):
            print(fibonacci(index), end=" ")
            index += 1
        print()


def fibonacci(n):
    """
    Computes the nth Fibonacci number using recursion.
    F(0) = 0, F(1) = 1, and for n > 1, F(n) = F(n-1) + F(n-2).
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Task 8
def isPalindrome(n):
    """
    Checks whether a given number is a palindrome.
    A number is a palindrome if it reads the same forward and backward.
    """
    if n == 0:
        return True
    if find_right_dig(n) == find_left_dig(n):
        return isPalindrome(remove_right_left_dig(n))
    return False


def find_left_dig(n):
    """
    Returns the leftmost digit of a given number.
    The leftmost digit is obtained by dividing the number until it's a single digit.
    """
    if n < 10:
        return n
    return find_left_dig(n // 10)


def find_right_dig(n):
    """
    Returns the rightmost digit of a given number.
    """
    if n == 0:
        return 0
    return n % 10


def number_length(n, count=0):
    """
    Returns the number of digits in a given number.
    This is done by repeatedly dividing the number by 10 until it becomes zero.
    """
    if n == 0:
        return count
    return number_length(n//10, count + 1)


def remove_right_left_dig(n):
    """
    Removes both the leftmost and rightmost digits from a given number.
    First removes the leftmost digit, then removes the rightmost digit.
    """
    left_dig = find_left_dig(n)
    n = (n - (left_dig * 10 ** (number_length(n) - 1)))
    return n // 10


################################ Tests ################################
print("---------------- task 1 ----------------")
hollow_pyramid(5)

print("---------------- task 2 ----------------")
geometric_progression(3, 2, 5)
geometric_progression(-2, 4, 6)
geometric_progression(6, -3, 3)

print("---------------- task 3 ----------------")
print(removeDigit(78452813, 8))
print(removeDigit(-75156, 5))
print(removeDigit(3333, 5))
print(removeDigit(4444, 4))

print("---------------- task 4 ----------------")
print(primeDigitProduct(124563))
print(primeDigitProduct(1875964))
print(primeDigitProduct(4444))

print("---------------- task 5 ----------------")
print(luckyNumber(118242))
print(luckyNumber(622888))

print("---------------- task 6 ----------------")
print(oddDigitsOnly(-123456))
print(oddDigitsOnly(7193))
print(oddDigitsOnly(2468))

print("---------------- task 7 ----------------")
fibonacciTriangle(5)

print("---------------- task 8 ----------------")
print(isPalindrome(12321))
print(isPalindrome(123456))
