class Game():

    def __init__(self, turn="X", tie=False, winner=None):
        self.turn = turn
        self.tie = tie
        self.winner = winner
        self.board = {
        'a1': None, 'b1': None, 'c1': None,
        'a2': None, 'b2': None, 'c2': None,
        'a3': None, 'b3': None, 'c3': None,
    }

    def play_game(self):
        print("Welcome to the game")
        self.render()
        self.get_move()

    def print_board(self):
        b = self.board
        print(f"""
        A   B   C
        1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
        2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
        3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)

    def print_message(self):
        if self.tie:
            print("You have drawn.")
        elif self.winner:
            print("You are the winner!")
        else:
            print(f"It's player {self.turn}'s turn")
    
    def get_move(self):
        
        while True:
            move = input(f"Enter a valid movie (example: A1): ").lower()
            if move in self.board and self.board[move] is None:
                self.board[move] = self.turn  
                break
            else:
                print("Invalid move. Try again.")
        self.render()

    def render(self):
        self.print_message()
        self.print_board()


game_instance = Game()
game_instance.play_game()


