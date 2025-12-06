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

        # Accumulator the total of concatenated numbers.
        total = 0
        # Get the lines of input
        # lines = self.file_reader.read_lines("day1/sample.txt")
        lines = self.file_reader.read_lines("day1/input.txt")

        current = 50

        for line in lines:
            direction = line[0]
            amount = int(line[1:])

            amount = amount % 100

            if direction == "R":
                current += amount
                current = current % 100

            elif direction == "L":
                # current -= amount
                # if current < 0:
                #     offset = abs(current) % 100
                #     current = 100 - offset

                if amount > current:
                    current = 100 - ((amount - current) % 100)
                else:
                    current -= amount

                # while current < 0:
                #     current += 100

            else:
                print("Unknown direction")
                break

            if current == 0:
                total += 1

            # print(direction)
            # print(amount)
            # print(current)
            # print()

        # Print success of value.
        self.ui.print_success(f"The total is: {total}")

    def solve_problem_2(self):
        """Solve problem 2"""

        # Accumulator the total of concatenated numbers.
        total = 0
        # Get the lines of input
        # lines = self.file_reader.read_lines("day1/sample.txt")
        lines = self.file_reader.read_lines("day1/input.txt")

        current = 50

        for line in lines:
            direction = line[0]
            amount = int(line[1:])

            times = 0

            if direction == "R":

                for _ in range(amount):
                    current += 1
                    if current == 100:
                        times += 1
                        current = 0

            elif direction == "L":

                for _ in range(amount):
                    current -= 1
                    if current == 0:
                        times += 1
                    if current == -1:
                        current = 99

            else:
                print("Unknown direction")
                break

            total += times

        # Print success of value.
        self.ui.print_success(f"The total is: {total}")
