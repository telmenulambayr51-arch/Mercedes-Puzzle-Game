def init_board(n_rows: int, n_cols: int) -> list[list[int]]:
    nums = list(range(1,n_rows * n_cols)) + [0]
    return [nums[idx:idx+n_cols] for idx in range( 0,n_rows * n_cols, n_cols)]

def draw_board(board: list[list[int]]):
     for row in board:
          print(" ".join("  " if num == 0 else f"{num:>2}" for num in row))

if __name__ == "__main__":
     n_rows = n_cols = 3
     board = init_board(n_rows, n_cols)
     draw_board(board)