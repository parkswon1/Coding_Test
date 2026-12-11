def solution(board):
    dp = [[0] * len(board[0]) for _ in range(len(board))]
    answer = 0

    for y in range(len(board)):
        for x in range(len(board[0])):
            if board[y][x] == 0:
                continue

            if y == 0 or x == 0:
                dp[y][x] = 1
            else:
                dp[y][x] = min(
                    dp[y-1][x],
                    dp[y][x-1],
                    dp[y-1][x-1]
                ) + 1

            answer = max(dp[y][x], answer)

    return answer ** 2