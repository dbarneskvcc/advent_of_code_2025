"""Day 1 module"""


class Day1:
    """Class for solving day 1 problem"""

    def __init__(self, ui, file_reader):
        """Constructor"""
        self.ui = ui
        self.file_reader = file_reader

    def run(self):
        """Run method"""
        choice = self.ui.display_problem_menu_and_get_response()
        while choice != self.ui.MAX_PROBLEM_MENU_CHOICES:
            if choice == 1:
                # Do Problem 1
                self.solve_problem_1()
            elif choice == 2:
                # Do Problem 2
                self.solve_problem_2()

            choice = self.ui.display_problem_menu_and_get_response()

    def solve_problem_1(self):
        """Solve problem 1"""

        # Accumulator the total number of times we land on zero.
        total = 0
        # Get the lines of input
        # lines = self.file_reader.read_lines("day1/sample.txt")
        lines = self.file_reader.read_lines("day1/input.txt")

        # Start the dial at 50
        current = 50

        # For each line of input
        for line in lines:
            direction = line[0]
            amount = int(line[1:])

            # Convert the amount to something in the range of 0 - 99 since
            # anything above that is just noise and more times around the dial
            amount = amount % 100

            # If the direction is right
            if direction == "R":
                # Add the amount to the current value and then mod by 100 to get actual value.
                current += amount
                current = current % 100

            # If the direction is left
            elif direction == "L":
                # If the amount is greater than the current value it will result in
                # flipping below zero. So, we figure out how much we will go past
                # zero and then mod it by 100 to bring it between 0 and 99. Then
                # subtract that value from 100 to get the value that the dial would be at.
                if amount > current:
                    current = 100 - ((amount - current) % 100)
                else:
                    # Else, we won't go below zero so we can just subtract the amount.
                    current -= amount

            # Else some kind of bad input data.
            else:
                print("Unknown direction")
                break

            # If count up the number of times we land on zero.
            if current == 0:
                total += 1

        # Print success of value.
        self.ui.print_success(f"The total is: {total}")

    def solve_problem_2(self):
        """Solve problem 2"""

        # Accumulator the total times we pass or land on zero.
        total = 0
        # Get the lines of input
        # lines = self.file_reader.read_lines("day1/sample.txt")
        lines = self.file_reader.read_lines("day1/input.txt")

        # Start dial at zero
        current = 50

        # For each line of input
        for line in lines:
            direction = line[0]
            amount = int(line[1:])

            # Counter for the number of times we pass or land on zero.
            times = 0

            # If the direction is right
            if direction == "R":
                # TODO: It would be good to do this somehow with math vs
                # this naive way of just looping the number of times in each move.
                # That said, this does work.

                # Loop the number of times in each move.
                for _ in range(amount):
                    # increment the current dial value by 1
                    current += 1
                    # When the dial hits 100, reset to 0 and increment the times counter.
                    if current == 100:
                        times += 1
                        current = 0

            # Else if the direction is left
            elif direction == "L":
                # Loop the number of times in each move.
                for _ in range(amount):
                    # decrement the current dial value by 1
                    current -= 1
                    # If the current value is zero, increment the times counter
                    if current == 0:
                        times += 1
                    # If the current value is -1, reset to 99.
                    if current == -1:
                        current = 99

            # Else, bad input data.
            else:
                print("Unknown direction")
                break

            # Accumulate the number of times we hit zero during that move.
            total += times

        # Print success of value.
        self.ui.print_success(f"The total is: {total}")
