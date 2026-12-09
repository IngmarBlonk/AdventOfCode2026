import aoc

board = [list(line) for line in aoc.lines(example=False)]
X = len(board[0])
Y = len(board)

def printboard(board):
    for line in board:
        print(''.join(line))

change = True
while change:
    change = False
    for y in range(Y):
        for x in range(X):
            if board[y][x] != '.':
                continue

            left = x > 0 and board[y][x-1] in ".FL-"
            right = x < X-1 and board[y][x+1] in ".7J-"
            top = y > 0 and board[y-1][x] in ".F7|"
            bottom = y < Y-1 and board[y+1][x] in ".LJ|"

            rleft = x > 0 and board[y][x-1] in "FL-"
            rright = x < X-1 and board[y][x+1] in "7J-"
            rtop = y > 0 and board[y-1][x] in "F7|"
            rbottom = y < Y-1 and board[y+1][x] in "LJ|"
            
            if rleft and rright and not rtop and not rbottom:
                board[y][x] = '-'
            elif not rleft and not rright and rtop and rbottom:
                board[y][x] = '|'
            elif not rleft and rright and not rtop and rbottom:
                board[y][x] = 'F'
            elif rleft and not rright and not rtop and rbottom:
                board[y][x] = '7'
            elif not rleft and rright and rtop and not rbottom:
                board[y][x] = 'L'
            elif rleft and not rright and rtop and not rbottom:
                board[y][x] = 'J'

            elif left and right and not top and not bottom:
                board[y][x] = '-'
            elif not left and not right and top and bottom:
                board[y][x] = '|'
            elif not left and right and not top and bottom:
                board[y][x] = 'F'
            elif left and not right and not top and bottom:
                board[y][x] = '7'
            elif not left and right and top and not bottom:
                board[y][x] = 'L'
            elif left and not right and top and not bottom:
                board[y][x] = 'J'
                
            change |= board[y][x] != '.'

    #printboard(board)
    #print()

cost = 0
for y in range(Y):
    for x in range(X):
        mul = {
            '|': 2,
            '-': 3,
            'F': 5,
            '7': 7,
            'L': 11,
            'J': 13,
        }
        tile = board[y][x]
        if tile in mul:
            cost += (1 + y + x * 1000) * mul[tile]

print(cost)
