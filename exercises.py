class Game():
    def __init__(self, turn="X", tie=False, winner=None):
        {
  'a1': None, 'b1': None, 'c1': None,
  'a2': None, 'b2': None, 'c2': None,
  'a3': None, 'b3': None, 'c3': None,
}
    def play_game(self):
        print("Welcome to the game")
    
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
        if (self.tie == True):
            print("You have drawn.")
    
    def render(self):
        Game.print_message()
        Game.print_board()

    

        
game_instance = Game()
game_instance.play_game()


try:
    move = input(f"Enter a valid move (example: A1): ").lower()
except NameError:
    print("Incorrect input, example: A1/A2")
