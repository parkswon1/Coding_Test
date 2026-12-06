def solution(elements):
    answer = set()
    I = len(elements)
    elements *= 2

    dp = [0]
    temp = 0

    for e in elements:
        temp += e
        dp.append(temp)

    for i in range(I):
        for j in range(1, I + 1):
            answer.add(dp[i + j] - dp[i])

    return len(answer)