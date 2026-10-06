import math
import sys
from src.services.ai import AI
from src.services.game import Game



class UI:
    def __init__(self):
        self.__game = Game()
        self.__ai = AI(5)
        self.__depth = 5
        self.__tokens = ["\U000026aa", "\U0001f534", "\U0001f7e1"]

    def print_board(self):
        board = self.__game.get_board()
        for row in board:
            for col in row:
                print(self.__tokens[col], end="")
            print()

    def player_turn(self):
        while True:
            raw = input(f"Player {self.__game.turn + 1}\nMake your selection (1-7): ").strip()
            try:
                col = int(raw) - 1
            except ValueError:
                print("Invalid input! Please type a number between 1 and 7.")
                continue

            if not self.__game.is_valid_column(col):
                print("Invalid column (out of range or full). Try again.")
                continue

            self.__game.drop_piece(col)
            self.print_board()

            if self.__game.winning_move(col):
                print(f"Player {(self.__game.turn ^ 1) + 1} wins!")
            elif self.__game.is_draw():
                print("Draw!")
            return

    def ai_turn(self):
        print("AI's turn... ")
        ai_col = self.__ai.minimax(
            self.__game.board, self.__depth, -math.inf, math.inf, True)[0]
        self.__game.drop_piece(ai_col)
        self.print_board()
        if self.__game.winning_move(ai_col):
            print("AI won!")
        if self.__game.is_draw():
            print("Draw!")

    def play(self):
        while not self.__game.game_over:
            self.player_turn()
            if not self.__game.game_over:
                self.player_turn()

    def play_with_ai(self):
        self.__ai.set_depth(self.__depth)
        while not self.__game.game_over:
            self.player_turn()
            if not self.__game.game_over:
                self.ai_turn()

    def run(self):
        while True:
            print("Welcome to Connect 4!")
            print("Select an option:")
            print("1. Play with AI")
            print("2. Play with another player")
            print("3. Exit")

            try:
                option = int(input("Your choice: ").strip())
            except ValueError:
                print("Invalid input! Please enter a number (1, 2 or 3).")
                continue

            if option == 1:
                while True:
                    print("You selected to play with AI.")
                    print("Select a difficulty:")
                    print("1. Easy")
                    print("2. Medium")
                    print("3. Hard")

                    try:
                        difficulty = int(input("Difficulty: ").strip())
                    except ValueError:
                        print("Invalid input! Please enter a number (1, 2 or 3).")
                        continue

                    if difficulty == 1:
                        self.__depth = 2
                    elif difficulty == 2:
                        self.__depth = 4
                    elif difficulty == 3:
                        self.__depth = 6
                    else:
                        print("Invalid option! Please choose 1, 2 or 3.")
                        continue

                    self.play_with_ai()
                    return

            elif option == 2:
                print("You selected to play with another player.")
                self.play()
                return

            elif option == 3:
                print("Goodbye!")
                sys.exit()

            else:
                print("Invalid option! Please choose 1, 2 or 3.")

