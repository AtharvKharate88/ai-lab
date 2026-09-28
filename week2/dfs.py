

def dls(state, goal, depth, path):

    if state == goal:
        return path

    if depth == 0:
        return None

    zero = state.index(0)
    r, c = divmod(zero, 3)

    for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
        nr, nc = r + dr, c + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            new_zero = nr * 3 + nc
            new_state = list(state)

            new_state[zero], new_state[new_zero] = \
                new_state[new_zero], new_state[zero]

            new_state = tuple(new_state)

            if new_state not in path:
                result = dls(
                    new_state,
                    goal,
                    depth - 1,
                    path + [new_state]
                )

                if result:
                    return result

    return None


def iddfs(start, goal):

    depth = 0

    while True:
        result = dls(start, goal, depth, [start])

        if result:
            return result

        depth += 1


start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

solution = iddfs(start, goal)

print("IDDFS Solution:")

for state in solution:
    print(state[0:3])
    print(state[3:6])
    print(state[6:9])
    print()