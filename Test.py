import tkinter as tk
import copy
root = tk.Tk()
root.geometry("784x784")
root.title("Chess")

class Game():
    def __init__(self):
        self.board = ChessBoard(self.createStartingPosition())
        self.board.position[0, 0].move((3, 7))
        print(self.board.isCheck())
    def createStartingPosition(self):
        position = {(x, y): None for x in range(8) for y in range(8)}
        for i in position:
            if i[1] == 6:
                position[i] = ChessPiece("pawn", "white", i)
            if i[1] == 1:
                position[i] = ChessPiece("pawn", "black", i)
            if i[1] == 0:
                if i[0] == 0 or i[0] == 7:
                    position[i] = ChessPiece("rook", "black", i)
                if i[0] == 1 or i[0] == 6:
                    position[i] = ChessPiece("knight", "black", i)
                if i[0] == 2 or i[0] == 5:
                    position[i] = ChessPiece("bishop", "black", i)
                if i[0] == 3:
                    position[i] = ChessPiece("queen", "black", i)
                if i[0] == 4:
                    position[i] = ChessPiece("king", "black", i)
            if i[1] == 7:
                if i[0] == 0 or i[0] == 7:
                    position[i] = ChessPiece("rook", "white", i)
                if i[0] == 1 or i[0] == 6:
                    position[i] = ChessPiece("knight", "white", i)
                if i[0] == 2 or i[0] == 5:
                    position[i] = ChessPiece("bishop", "white", i)
                if i[0] == 3:
                    position[i] = ChessPiece("queen", "white", i)
                if i[0] == 4:
                    position[i] = ChessPiece("king", "white", i)
        return position


    def click(self, click):
        pos = (int((click.x - 8)/96), int((click.y - 8)/96))
        self.gameLoop(pos)

    def gameLoop(self, pos):
        if self.board.position[pos] != None and self.board.position[pos].color == self.board.turn:
            self.board.moves = self.board.position[pos].calcLegalMoves(self.board.position[pos].calcMoves())

class ChessBoard:
    def __init__(self, position):
        self.turn = "white"
        self.position = position
        self.createImage()
        
    
    def createImage(self):
        self.canvas = tk.Canvas(root, width=784, height=784)
        self.canvas.bind("<Button-1>", lambda click: game.click(click))
        self.canvas.pack()
        self.board_img = tk.PhotoImage(file="Images/Boards/board.png")
        self.canvas.create_image(0, 0, anchor="nw", image=self.board_img)
        for piece in self.position.values():
            if piece != None:
                piece.board = self
                piece.item = piece.board.canvas.create_image(piece.pos[0] * 96 + 56, piece.pos[1] * 96 + 56, image=piece.image)

    def isCheck(self):
        for piece in self.position.values():
            if piece != None and piece.color != self.turn:
                for pos in piece.calcMoves():
                    if (self.position[pos] != None) and (self.position[pos].type == "king") and (self.position[pos].color == self.turn):
                        return True
        return False


class ChessPiece:
    def __init__(self, type, color, pos):
        self.type = type
        self.color = color
        self.pos = pos
        self.image = tk.PhotoImage(file="Images/Pieces/" + self.type + "_" + self.color + ".png")
        self.setMoveset()

    def setMoveset(self):
        match self.type:
            case "rook":
                self.moveset = [(-1, 0), (0, -1), (1, 0), (0, 1)]
                self.oneMove = False
            case "knight":
                self.moveset = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]
                self.oneMove = True
            case "bishop":
                self.moveset = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
                self.oneMove = False
            case "queen":
                self.moveset = [(-1, 0), (0, -1), (1, 0), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
                self.oneMove = False
            case "king":
                self.moveset = [(-1, 0), (0, -1), (1, 0), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
                self.oneMove = True
            case "pawn":
                if self.color == "white":
                    self.direction = -1
                else:
                    self.direction = 1
    

    def move(self, pos):
        self.board.position[self.pos] == None
        if pos == None:
            self.board.canvas.delete(self.item)
        else:
            if self.board.position[pos] != None:
                self.board.position[pos].move(None)
            self.board.canvas.coords(self.item, pos[0] * 96 + 56, pos[1] * 96 + 56)
        self.board.position[pos] = self
        self.pos = pos

    def calcMoves(self):
        moves = []
        if hasattr(self, "moveset"):
            for direction in self.moveset:
                pos = self.pos
                while True:
                    pos = (pos[0] + direction[0], pos[1] + direction[1])
                    if not pos in self.board.position:
                        break
                    if self.board.position[pos] == None:
                        moves.append(pos)
                    else:
                        if self.board.position[pos].color != self.color:
                            moves.append(pos)
                        break
                    if self.oneMove:
                        break
        if self.type == "pawn":
            if self.board.position[(self.pos[0], self.pos[1] + 1 * self.direction)] == None:
                moves.append((self.pos[0], self.pos[1] + 1 * self.direction))
                if self.board.position[(self.pos[0], self.pos[1] + 2 * self.direction)] == None:
                    moves.append((self.pos[0], self.pos[1] + 2 * self.direction))
            if self.pos[0] != 7:
                if self.board.position[(self.pos[0] + 1, self.pos[1] + 1 * self.direction)] != None and self.board.position[(self.pos[0] + 1, self.pos[1] + 1 * self.direction)].color != self.color:
                    moves.append((self.pos[0] + 1, self.pos[1] + 1 * self.direction))
            if self.pos[0] != 0:
                if self.board.position[(self.pos[0] - 1, self.pos[1] + 1 * self.direction)] != None and self.board.position[(self.pos[0] - 1, self.pos[1] + 1 * self.direction)].color != self.color:
                    moves.append((self.pos[0] - 1, self.pos[1] + 1 * self.direction))
        return moves
    
    def calcLegalMoves(self, moves):
        legalMoves = []
        for pos in moves:
            board = copy.deepcopy(self.board.position)
            piece = board.position[self.pos]
            board.position[self.pos] == None
            board.position[pos] == piece
            if(board.isCheck()):
                legalMoves.append(pos)
        return legalMoves
global game 
game = Game()



root.mainloop()