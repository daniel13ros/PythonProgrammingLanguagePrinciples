# Written by Daniel Rosman 211765565

import random


# Task 4 - TrapezRule
def TrapezRule(f, a, b, n):
    """
        Calculate the integral of a function using the Trapez Rule.

        Parameters:
            f (function): The function to integrate. Must take a single float argument and return a float.
            a (float): The lower limit of integration.
            b (float): The upper limit of integration.
            n (int): The number of divisions.

        Variables:
            h : The step width in dividing the integration domain into equal sections
            res : The result of the integral by the sum of a and b and multiply by half

        Returns:
            float: The approximate value of the definite integral of f from a to b.

    """
    h = (b - a) / n
    res = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        res += f(a + i * h)
    return res * h


# Task 5 - Game
def Game():
    """
        Starts the guessing game where the user tries to guess a randomly generated 3-digit number.
        The game gives hints and updates the score based on the user's input. The game ends
        when the user guesses correctly or runs out of points.
        """

    print("Welcome to game!")
    score = 100
    penalty = -10

    def randomise_number():
        """
                Generates a random 3-digit number between 100 and 999.

                Returns:
                    int: A random 3-digit number.
                """
        number = random.randint(100, 999)
        return number

    def random_hint():
        """
               Randomly selects a hint index from 1 to 6.

               Returns:
                   int: A random hint index between 1 and 6.
               """
        return random.randint(1, 6)

    def get_number_from_user():
        """
                Prompts the user to input a 3-digit number for guessing. If the user enters an invalid input,
                they are prompted again.

                Returns:
                    int or None: The user's guess, or None if the user finishes the game.
                """
        try:
            guess = input("Enter number / Enter to finish: ")
            if guess.strip() == "":
                return None
            return int(guess)
        except KeyboardInterrupt:
            print("\nGame interrupted.")
            exit()  # Exit the program gracefully
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            return get_number_from_user()

    def printF1(msg, f):
        """
                Prints a message if the provided function returns True.

                Args:
                    msg (str): The message to print.
                    f (function): A function that returns a boolean value.
                """
        if f():
            print(msg)

    def printF2(msg, f):
        """
               Prints a message a number of times determined by the result of the provided function.

               Args:
                   msg (str): The message to print.
                   f (function): A function that returns an integer representing the number of prints.
               """
        for _ in range(f()):
            print(msg)

    sum = lambda x: int(str(x)[0]) + int(str(x)[1]) + int(str(x)[2])
    """
        Calculates the sum of the digits of a 3-digit number.

        Args:
            x (int): The 3-digit number.

        Returns:
            int: The sum of the digits.
        """

    mul = lambda x: int(str(x)[0]) * int(str(x)[1]) * int(str(x)[2])
    """
        Calculates the product of the digits of a 3-digit number.

        Args:
            x (int): The 3-digit number.

        Returns:
            int: The product of the digits.
        """

    def even_digits(x):
        """
                Returns a string of 'X' and '-' where 'X' represents even digits of the number and '-' represents odd digits.

                Args:
                    x (int): The 3-digit number.

                Returns:
                    str: A string representing the even digits of the number.
                """
        x_to_str = str(x)
        str_to_return = ""
        for i in x_to_str:
            if int(i) % 2 == 0:
                str_to_return += "X"
            else:
                str_to_return += "-"
        return str_to_return

    def big_digits(x):
        """
                Returns a string of 'X' and '-' where 'X' represents digits greater than 5, and '-' represents digits 5 or less.

                Args:
                    x (int): The 3-digit number.

                Returns:
                    str: A string representing the large digits of the number.
                """
        x_to_str = str(x)
        str_to_return = ""
        for i in x_to_str:
            if int(i) > 5:
                str_to_return += "X"
            else:
                str_to_return += "-"
        return str_to_return

    def ascending(x):
        """
                Checks if the digits of the 3-digit number are in ascending order.

                Args:
                    x (int): The 3-digit number.

                Returns:
                    bool: True if the digits are in ascending order, False otherwise.
                """
        x_to_str = str(x)
        first_dig = int(x_to_str[0])
        second_dig = int(x_to_str[1])
        third_dig = int(x_to_str[2])
        if first_dig < second_dig < third_dig:
            return True
        else:
            return False

    def prime_digits(x):
        """
               Returns a string of 'X' and '-' where 'X' represents prime digits (2, 3, 5, 7),
               and '-' represents non-prime digits.

               Args:
                   x (int): The 3-digit number.

               Returns:
                   str: A string representing the prime digits of the number.
               """
        x_to_str = str(x)
        str_to_return = ""
        for i in x_to_str:
            if int(i) in [2, 3, 5, 7]:
                str_to_return += "X"
            else:
                str_to_return += "-"
        return str_to_return

    random_number = randomise_number()
    hints = {1: sum, 2: mul, 3: even_digits, 4: big_digits, 5: ascending, 6: prime_digits}
    while score > 0:
        hint_index = random_hint()

        if hint_index == 1:
            printF1(f"\nsum: {hints[1](random_number)}", lambda: True)
        if hint_index == 2:
            printF1(f"\nmul: {hints[2](random_number)}", lambda: True)
        if hint_index == 5:
            printF1(f"\nascending: {hints[5](random_number)}", lambda: True)
        elif hint_index in [3, 4, 6]:
            printF2(f"\n{hints[hint_index].__name__}: {hints[hint_index](random_number)}", lambda: 1)

        guess = get_number_from_user()

        if guess is None:
            print("Game Over!")
            break

        if guess < 100 or guess > 999:
            print("Wrong input, must be between 100 - 999")
        else:
            if guess == random_number:
                print("\nYes, correct! You win", score, "points")
                break
            else:
                score += penalty

        if score == 0:
            print("Game over!!!")
            break


if __name__ == '__main__':
    print(TrapezRule(lambda x: x ** 9, 0.0, 10.0, 10000), "\n")
    Game()
