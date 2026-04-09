import copy
import tkinter as tk
root = tk.Tk()
root.geometry("784x784")
root.title("Chess")
class Chessboard():
    def __init__(self, fen="rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"):
        self.loadPosition(fen)
        self.moves = []

    def loadPosition(self, fen):
        self.position = {}
        self.castlingK = False
        self.castlingQ = False
        self.castlingk = False
        self.castlingq = False
        fen = fen.split(" ")
        pos = (0, 0)
        for char in fen[0]:
            if char.isalpha():
                if char.isupper():
                    color = "w"
                if char.islower():
                    color = "b"
                self.position[pos] = self.Chesspiece(self, char.lower(), color, pos)
                pos = (pos[0] + 1, pos[1])
            if char.isdigit():
                pos = (pos[0] + int(char), pos[1])
            if char == '/':
                pos = (0, pos[1] + 1)
        self.turn = str(fen[1])
        for char in fen[2]:
            if char == 'K': self.castlingK = True
            if char == 'Q': self.castlingQ = True
            if char == 'k': self.castlingk = True
            if char == 'q': self.castlingq = True
        if fen[3] != "-":
            self.enpassant = (ord(fen[3][0]) - ord('a'), 8-int(fen[3][1]))
        self.halfmoves = int(fen[4])
        self.fullmoves = int(fen[5])

    
    def createVisuals(self):
        self.canvas = tk.Canvas(root, width=784, height=784)
        self.image = tk.PhotoImage(file="Images/Boards/board.png")
        self.canvas.create_image(0, 0, anchor="nw", image=self.image)
        board.canvas.bind("<Button-1>", lambda click: self.inputManager(click))
        self.canvas.pack()
        self.visuals = {}
        self.images = {}
        for piece in self.position.values():
            self.images[piece] = tk.PhotoImage(file = "Images/Pieces/" + piece.image + ".png")
            self.visuals[piece] = self.canvas.create_image(piece.pos[0] * 96 + 56, piece.pos[1] * 96 + 56, image=self.images[piece])
    

    def updateVisuals(self):
        for piece in self.position.values():
            self.canvas.coords(self.visuals[piece], 0, 0)
            self.canvas.coords(self.visuals[piece], piece.pos[0] * 96 + 56, piece.pos[1] * 96 + 56)

    def isCheck(self, position):
        moves = []
        for piece in position.values():
            if piece.color != self.turn:
                moves += piece.calcMoves(position)
        for move in moves:
            if move in position and position[move].type == "k":
                return True
        return False
        
    def calcLegal(self, piece):
        legal = []
        for move in piece.calcMoves(self.position):
            position = copy.deepcopy(self.position)
            position[piece.pos].move(position, move)
            if not self.isCheck(position):
                legal.append(move)
        return legal

    def inputManager(self, input):
        pos = (int((input.x-8)/96), int((input.y - 8)/96))
        if pos in self.position and self.position[pos].color == self.turn:
            self.moves = self.calcLegal(self.position[pos])
            self.piece = self.position[pos]
        else:
            for move in self.moves:
                if pos == move:
                    if pos in self.position:
                        self.canvas.delete(self.visuals[self.position[pos]])
                    self.piece.move(self.position, pos)
                    board.updateVisuals()
                    if self.turn == "w": self.turn = "b"
                    elif self.turn == "b": self.turn = "w"
        

    class Chesspiece():
        def __init__(self, board, type, color, pos):
            self.type = type
            self.color = color
            self.pos = pos
            self.image = self.type + "_" + self.color
            self.setMoveset()
            self.set(board, pos)

        def set(self, board, pos):
            board.position[pos] = self

        def move(self, position, pos=None):
            del position[self.pos]
            if pos != None:
                position[pos] = self
                self.pos = pos

                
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
                case "p":
                    if self.color == "w":
                        self.direction = -1
                    if self.color == "b":
                        self.direction = 1
                    
        def calcMoves(self, position):
            moves = []
            if hasattr(self, "moveset"):
                for direction in self.moveset:
                    pos = self.pos
                    while True:
                        pos = (pos[0] + direction[0], pos[1] + direction[1])
                        if 0 <= pos[0] <= 7 and 0 <= pos[1] <= 7:
                            if not pos in position:
                                moves.append(pos)
                            else:
                                if position[pos].color != self.color:
                                    moves.append(pos)
                                break
                        else:
                            break
                        if self.onemove:
                            break
            if self.type == "p":
                if not (self.pos[0], self.pos[1] + 1 * self.direction) in position:
                    moves.append((self.pos[0], self.pos[1] + 1 * self.direction))
                    if self.color == "w":
                        if self.pos[1] == 6 and not (self.pos[0], self.pos[1] + 2 * self.direction) in position:
                            moves.append((self.pos[0], self.pos[1] + 2 * self.direction))
                    if self.color == "b":
                        if self.pos[1] == 1 and not (self.pos[0], self.pos[1] + 2 * self.direction) in position:
                            moves.append((self.pos[0], self.pos[1] + 2 * self.direction))
                if (self.pos[0] + 1, self.pos[1] + 1 * self.direction) in position and position[(self.pos[0] + 1, self.pos[1] + 1 * self.direction)].color != self.color:
                    moves.append((self.pos[0] + 1, self.pos[1] + 1 * self.direction))
                if (self.pos[0] - 1, self.pos[1] + 1 * self.direction) in position and position[(self.pos[0] - 1, self.pos[1] + 1 * self.direction)].color != self.color:
                    moves.append((self.pos[0] - 1, self.pos[1] + 1 * self.direction))
                            
            print(moves)
            return moves
        

board = Chessboard("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1")
board.createVisuals()

root.mainloop()