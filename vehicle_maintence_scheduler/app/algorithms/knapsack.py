def knapsack(tasks, max_hours):
    n = len(tasks)

    dp = [[0 for _ in range(max_hours + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        duration = tasks[i - 1]["Duration"]
        impact = tasks[i - 1]["Impact"]

        for w in range(max_hours + 1):

            if duration <= w:
                dp[i][w] = max(
                    impact + dp[i - 1][w - duration],
                    dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    selected_tasks = []
    w = max_hours

    for i in range(n, 0, -1):

        if dp[i][w] != dp[i - 1][w]:

            task = tasks[i - 1]

            selected_tasks.append(task)

            w -= task["Duration"]

    return {
        "BestImpact": dp[n][max_hours],
        "SelectedTasks": selected_tasks
    }