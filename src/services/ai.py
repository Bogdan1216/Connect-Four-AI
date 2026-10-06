import copy
import math
from src.domain.board import HEIGHT, WIDTH, Board


class AI:
    def __init__(self, depth: int):
        """
        Initializes the AI player.

        :param depth: maximum depth used by the minimax algorithm
        """
        self.__depth = depth
        self.__columns_array = [3, 2, 4, 1, 5, 0, 6]
        self.__AI = 2
        self.__HUMAN = 1
        self.__MAX_VALUE = (1 << 63) - 1

    # This function sets the depth for the alpha beta pruning algorithm
    def set_depth(self, depth: int):
        """
        This function sets the depth for the alpha beta pruning algorithm


        :param depth: new maximum search depth
        """
        self.__depth = depth

    # This function checks if the game has been won by one either of the human or the AI
    def winning_move(self, board: Board, player: int):
        """
        Checks if the given player has a winning configuration on the board.

        A winning configuration means four consecutive pieces belonging to the same player, aligned: horizontally, vertically,diagonally (both directions)

        :param board: Current game board.
        :param player: Player identifier (1 = human, 2 = AI).
        :return: True if the player has four in a row, False otherwise.
        """

        # Look after horizontal locations for win
        for row in range(HEIGHT):
            for col in range(WIDTH - 3):
                if board.board[row][col] == board.board[row][col + 1] == board.board[row][col + 2] == board.board[row][
                    col + 3] == player:
                    return True

        for row in range(HEIGHT - 3):
            # Look after vertical locations for win
            for col in range(WIDTH):
                if board.board[row][col] == board.board[row + 1][col] == board.board[row + 2][col] == \
                        board.board[row + 3][col] == player:
                    return True
            # Look after diagonals for win
            for col in range(WIDTH - 1, 2, -1):
                if board.board[row][col] == board.board[row + 1][col - 1] == board.board[row + 2][col - 2] == \
                        board.board[row + 3][col - 3] == player:
                    return True
            for col in range(WIDTH - 3):
                if board.board[row][col] == board.board[row + 1][col + 1] == board.board[row + 2][col + 2] == \
                        board.board[row + 3][col + 3] == player:
                    return True
        return False




    def get_tokens_score(self, tokens: list):
        """
        This function returns the score for a certain made by AI
        Evaluates a sequence of four positions on the board and returns a score.

        Scoring strategy:
        - 4 AI tokens           -> very high score (winning position)
        - 3 AI + 1 empty        -> positive score
        - 2 AI + 2 empty        -> small positive score
         - 3 human + 1 empty     -> negative score (threat to block)

        :param tokens: List of four values from the board.
        :return: Integer score representing how favorable the sequence is for the AI.
         """
        score = 0

        cnt = tokens.count(self.__AI)
        opponent_cnt = tokens.count(self.__HUMAN)

        if cnt == 4:
            score += 1000
        elif opponent_cnt == 0:
            if cnt == 3:
                score += 100
            elif cnt == 2:
                score += 1
        if opponent_cnt == 3 and cnt == 0:
            score -= 10

        return score

    # This function returns the score for a certain board
    def get_board_score(self, board: Board):
        """
        Computes a heuristic score for the entire board.

        The board is evaluated by checking:vertical alignments ,horizontal alignments, diagonal alignments (both directions)

        Central columns are evaluated first to encourage better positioning.

        :param board: Current game board.
        :return: Integer score representing how favorable the board is for the AI.
        """
        score = 0

        # Check score for vertical alignment
        # The more a column is close to the center, the more it's valuable
        for col in self.__columns_array:
            col_array = [i for i in list(board.board[:, col])]
            for row in range(HEIGHT - 3):
                tokens = col_array[row:row + 4]
                score += self.get_tokens_score(tokens)

        # Check score for horizontal alignment
        for row in range(HEIGHT):
            row_array = [i for i in list(board.board[row, :])]
            for col in range(WIDTH - 3):
                tokens = row_array[col:col + 4]
                score += self.get_tokens_score(tokens)

        # Check score for diagonals alignment
        for row in range(HEIGHT - 3):
            for col in range(WIDTH - 3):
                tokens = [board.board[row + i][col + i] for i in range(4)]
                score += self.get_tokens_score(tokens)

        for row in range(HEIGHT - 3):
            for col in range(WIDTH - 3):
                tokens = [board.board[row + 3 - i][col + i] for i in range(4)]
                score += self.get_tokens_score(tokens)

        return score


    def get_next_open_row(self, board: Board, col: int):
        """
        This function returns the next open row for a certain column
        Finds the lowest available row in a given column.

        :param board: Current game board.
        :param col: Column index (0-based).
        :return: Index of the first free row in that column.
         """
        for row in range(HEIGHT):
            if board.board[row][col] == 0:
                return row
        return 0


    def is_valid_location(self, board: Board, col: int):
        """
        Checks whether a column is valid for placing a new piece.

        A column is valid if it is not full.

        :param board: Current game board.
        :param col: Column index (0-based).
        :return: True if the column is not full, False otherwise.
        """
        return board.board[HEIGHT - 1][col] == 0


    def get_valid_columns(self, board: Board):
        """
        This function returns all the valid columns
        Returns a list of all columns where a new piece can be placed.

        Columns are returned in a preferred order (center first).

        :param board: Current game board.
        :return: List of valid column indices.
        """
        return [int(col) for col in self.__columns_array if self.is_valid_location(board, col)]


    def drop_piece(self, board: Board, col: int, player: int):
        """
        This function performs the move for a certain column
        Simulates dropping a piece for a player into a given column.

        The piece is placed in the lowest available row of that column.

        :param board: Current game board.
        :param col: Column index (0-based).
        :param player: Player identifier (1 = human, 2 = AI).
        """
        board.board[self.get_next_open_row(board, col)][col] = player


    def terminal(self, board: Board):
        """
        This function checks if the game is over
        Checks whether the current board state is terminal.

        A state is terminal if:
        - the AI has won
        - the human player has won
        - there are no valid moves left (draw)

        :param board: Current game board.
        :return: True if the game is over, False otherwise.
        """
        return self.winning_move(board, self.__AI) or self.winning_move(board, self.__HUMAN) or len(
            self.get_valid_columns(board)) == 0


    def minimax(self, board: Board, depth: int, alpha: int, beta: int, maximizingPlayer: bool):
        """
        This function returns the best move for the AI, based on the minimax algorithm, with alpha-beta pruning.
         A pair of numbers is returned, composed by the column and the score

        :param board: Current game board.
        :param depth: Current depth in the search tree.
        :param alpha: Alpha value used for pruning.
        :param beta: Beta value used for pruning.
        :param maximizingPlayer: True if it is the AI's turn, False if it is the human's turn.
        :return: A tuple (best_column, score).
        """
        valid_columns = self.get_valid_columns(board)

        terminal = self.terminal(board)

        if depth == 0 or terminal:
            if terminal:
                if self.winning_move(board, self.__AI):
                    return (None, self.__MAX_VALUE)

                elif self.winning_move(board, self.__HUMAN):
                    return (None, -self.__MAX_VALUE)

                else:
                    return (None, 0)
            else:
                return (None, self.get_board_score(board))

        if maximizingPlayer:
            value = -math.inf
            column = valid_columns[0]

            if depth == self.__depth:
                for col in valid_columns:
                    new_board = copy.deepcopy(board)
                    self.drop_piece(new_board, col, self.__AI)
                    if self.winning_move(new_board, self.__AI):
                        return col, None

            for col in valid_columns:
                new_board = copy.deepcopy(board)
                self.drop_piece(new_board, col, self.__AI)
                new_score = self.minimax(new_board, depth - 1, alpha, beta, False)[1]

                if new_score > value:
                    value = new_score
                    column = col

                alpha = max(alpha, value)
                if alpha >= beta:
                    break
            return column, value

        else:
            value = math.inf
            column = valid_columns[0]
            for col in valid_columns:
                new_board = copy.deepcopy(board)
                self.drop_piece(new_board, col, self.__HUMAN)
                new_score = self.minimax(new_board, depth - 1, alpha, beta, True)[1]
                if new_score < value:
                    value = new_score
                    column = col
                beta = min(beta, value)
                if alpha >= beta:
                    break
            return column, value