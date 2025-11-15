def means_end_analysis(start: str, goal: str):
    steps = []
    current = list(start)
    goal = list(goal)

    i = 0
    while i < len(current) or i < len(goal):
        if i < len(current) and i < len(goal):
            if current[i] != goal[i]:
                steps.append(f"Replace '{current[i]}' with '{goal[i]}' at position {i}")
                current[i] = goal[i]
            i += 1

        elif i >= len(current):
            current.append(goal[i])
            steps.append(f"Insert '{goal[i]}' at position {i}")
            i += 1

        elif i >= len(goal):
            removed_char = current.pop(i)
            steps.append(f"Delete '{removed_char}' from position {i}")

    return steps, ''.join(current)


if __name__ == "__main__":
    start_string = "cat"
    goal_string = "doge"

    steps, result = means_end_analysis(start_string, goal_string)

    print(f"Start: {start_string}")
    print(f"Goal : {goal_string}")

    print("\nSteps:")
    for step in steps:
        print(" -", step)

    print(f"\nFinal result: {result}")
