def solve(board,row,n):
    if row==n:
        for r in board:
            print(r)
        return True
    for col in range(n):
        safe=True
        for i in range(row):
            q_col=board[i].index(1) if 1 in board[i] else -1
            if q_col!=-1 and (q_col==col) or abs(q_col-col)==abs(row-i):
                safe=False
                break
        if safe:
            board[row][col]=1
            if solve(board,row+1,n):
                return True
            board[row][col]=0
    return False
n=5
board=[[0]*n for _ in range(n)]
solve(board,0,n)
