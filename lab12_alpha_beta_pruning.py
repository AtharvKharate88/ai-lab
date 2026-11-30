import math

def alpha_beta(node, depth, alpha, beta, maximizing, tree):
    if depth == 0 or not isinstance(tree[node], list):
        return tree[node]

    if maximizing:
        max_eval = -math.inf
        for child in tree[node]:
            eval = alpha_beta(child, depth - 1, alpha, beta, False, tree)
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                print(f"  Pruning at node {child}")
                break
        return max_eval
    else:
        min_eval = math.inf
        for child in tree[node]:
            eval = alpha_beta(child, depth - 1, alpha, beta, True, tree)
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                print(f"  Pruning at node {child}")
                break
        return min_eval

tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': ['H', 'I'],
    'E': ['J', 'K'],
    'F': ['L', 'M'],
    'G': ['N', 'O'],
    'H': 3,
    'I': 5,
    'J': 2,
    'K': 9,
    'L': 0,
    'M': 7,
    'N': 4,
    'O': 8
}

print("Alpha-Beta Pruning on game tree:")
result = alpha_beta('A', 3, -math.inf, math.inf, True, tree)
print(f"\nOptimal value at root: {result}")
