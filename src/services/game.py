from src.domain.board import Board, WIDTH, HEIGHT
import numpy as np


class Game:
    def __init__(self):
        """
        Initializes a new Connect Four game.
        Player 1 starts, and the game is not over initially.
         """
        self.__board = Board()
        self.__turn = 0
        self.__game_over = False

    @property
    def game_over(self):
        return self.__game_over

    @game_over.setter
    def game_over(self, value):
        self.__game_over = value

    @property
    def turn(self):
        return self.__turn

    @property
    def board(self):
        return self.__board

    def get_board(self):
        return np.flip(self.__board.board, 0)

    def change_turn(self):
        self.__turn = self.__turn ^ 1


    def drop_piece(self, col: int):
        """
        This function drops a piece in a certain column

        Drops a piece for the current player into the given column.

        The piece will occupy the lowest available row in that column.
        After the move, the turn is changed to the other player.

           :param col: column index (0-based)
           :raises ValueError: if the column is invalid or already full
         """
        self.__board.board[self.get_free_row(col)][col] = self.__turn + 1
        self.change_turn()


    def is_valid_column(self, col: int):
        """
        This function checks if a certain column is valid and not full
         :param col: column index (0-based)
         :return: True if the column exists and is not full, False otherwise
        """
        return col >= 0 and col < WIDTH and self.__board.board[HEIGHT - 1][col] == 0


    def get_free_row(self, col: int):
        """
        This function returns the next open row for a certain column

        Returns the first available row in a given column.

        :param col: column index (0-based)
        :return: row index where a piece can be placed
        """
        for row in range(HEIGHT):
            if self.board.board[row][col] == 0:
                return row
        return HEIGHT


    def is_draw(self):
        """
        This function checks if the game ends as a draw

        A draw occurs when the board is completely full
        and no player has won.

        :return: True  draw, False otherwise
        """
        return np.all(self.__board.board != 0)


    def winning_move(self, col: int):
        """
        This function checks if a certain move is a winning move

        Checks whether the last move played in the given column resulted in a win.

        The function checks: vertical alignment, horizontal alignment, both diagonal directions

        If a winning configuration is found, the game is marked as over.

        :param col: column where the last piece was dropped
        :return: True if the move created four in a row, False otherwise
        """

        row = self.get_free_row(col) - 1
        if row == -1:
            return False

        if row >= 3 and self.__board.board[row][col] == self.__board.board[row - 1][col] == self.__board.board[row - 2][
            col] == self.__board.board[row - 3][col]:
            self.__game_over = True
            return True

        for gap in range(4):
            top_x = row - gap
            top_y = col + gap

            if top_y < WIDTH and top_y - 3 >= 0:
                if self.__board.board[row][top_y] == self.__board.board[row][top_y - 1] == self.__board.board[row][
                    top_y - 2] == self.__board.board[row][top_y - 3]:
                    self.__game_over = True
                    return True
                if top_x >= 0 and top_x + 3 < HEIGHT:
                    if self.__board.board[top_x][top_y] == self.__board.board[top_x + 1][top_y - 1] == \
                            self.__board.board[top_x + 2][top_y - 2] == self.__board.board[top_x + 3][top_y - 3]:
                        self.__game_over = True
                        return True

            top_y = col - gap

            if top_x >= 0 and top_y >= 0 and top_x + 3 < HEIGHT and top_y + 3 < WIDTH:
                if self.__board.board[top_x][top_y] == self.__board.board[top_x + 1][top_y + 1] == \
                        self.__board.board[top_x + 2][top_y + 2] == self.__board.board[top_x + 3][top_y + 3]:
                    self.__game_over = True
                    return True

        return False