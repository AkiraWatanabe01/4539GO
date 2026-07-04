EMPTY = 0
BLACK = 1
WHITE = 2


class Board:
    def __init__(self, size=9):
        self.size = size
        self.board = [[EMPTY for _ in range(size)] for _ in range(size)]

    def inside(self, x, y):
        return 0 <= x < self.size and 0 <= y < self.size

    def get(self, x, y):
        return self.board[y][x]

    def set(self, x, y, color):
        self.board[y][x] = color

    def print_board(self):
        stone = {
            EMPTY: "・",
            BLACK: "●",
            WHITE: "○"
        }

        print("  ", end="")
        for x in range(self.size):
            print(x, end=" ")
        print()

        for y in range(self.size):
            print(y, end=" ")
            for x in range(self.size):
                print(stone[self.board[y][x]], end=" ")
            print()

