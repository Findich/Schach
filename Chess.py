import tkinter as tk
import copy
root = tk.Tk()
root.geometry("784x784")
root.title("Chess")

class Game():
    def __init__(self):
        self.board = Chessboard("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR")
        self.updateVisuals(self.board)

    def updateVisuals(self, board):
        print("update")
        board.canvas = tk.Canvas(root, width=784, height=784)
        board.image = tk.PhotoImage(file="Images/Boards/board.png")
        board.canvas.create_image(0, 0, anchor="nw", image=board.image)
        board.canvas.pack()




class Chessboard():
    def __init__(self, fen):
        self.turn = "w"
        self.position = fen

    def loadPosition(self, fen):
        position = {(x, y): None for x in range(8) for y in range(8)}
        pos = (0, 0)
        type = None
        fen = fen.split(" ")
        for char in fen[0]:
            if char.isalpha():
                type = char
                pos = (pos[0] + 1, pos[1])
                position[pos] = Chesspiece(self, char, pos)
            if char.isdigit():
                pos = (pos[0] + int(char), pos[1])
            if char == '/':
                pos = (pos[0], pos[1] + 1)
            if char == " ":
                break
        self.turn = fen[1]
        self.rochade = fen[2]
        self.passant = fen[3]
        self.drawrule = fen[4]
        self.move = fen[5]
        return position
            

    def isCheck(self):
        moves = []
        for piece in self.position:
            if piece != self.turn:
                moves.append(piece.calcMoves())
        for move in moves:
            if move in self.position and self.position[move].type == "king":
                return True
        return False
        
    def calcLegal(self, piece, moves):
        legal = []
        for move in moves:
            position = copy.deepcopy(self.position)
            position[piece.pos].move(position, move)
            if not self.isCheck():
                legal.append[move]
        return legal
                





class Chesspiece():
    def __init__(self, board, type, pos):
        self.type = type
        self.pos = pos
        self.setMoveset()
        self.set(board, pos)

    def set(self, board, pos):
        board.position[pos] = self

    def move(self, board, pos=None):
        del board.position[self.pos]
        if pos != None:
            board.position[pos] = self
            
    def setMoveset(self):
        perpendicular = [(-1, 0), (0, -1), (1, 0), (0, 1)]
        diagonal = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
        knight = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]
        match self.type:            
            case "r":
                self.moveset = perpendicular
                self.onemove = False
            case "n":
                self.moveset = knight
                self.onemove = True
            case "b":
                self.moveset = diagonal
                self.onemove = False
            case "q":
                self.moveset = perpendicular + diagonal
                self.onemove = False
            case "k":
                self.moveset = perpendicular + diagonal
                self.onemove = True
                
    def calcMoves(self, board):
        moves = []
        if hasattr(self, "moveset"):
            for direction in self.moveset:
                pos = self.pos
                while True:
                    pos = (pos[0] + direction[0], pos[1] + direction[1])
                    if not pos in board.position:
                        break
                    if board.position[pos] == None:
                        moves.append(pos)
                    else:
                        if board.position[pos].type.isupper() != self.type.isupper():
                            moves.append(pos)
                        break
                    if self.oneMove:
                        break
                    
game = Game()
root.mainloop()