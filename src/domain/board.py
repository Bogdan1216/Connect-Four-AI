WIDTH = 7
HEIGHT = 6
import numpy as np


class Board:
    def __init__(self):
        """
        Initializes an empty Connect Four board.
        The board is represented as a 6x7 matrix (HEIGHT x WIDTH),
        where:
            0 = empty cell
            1 = player 1
            2 = player 2
        """
        self.__board = np.zeros((HEIGHT, WIDTH), dtype=int)

    @property
    def board(self):
        return self.__board