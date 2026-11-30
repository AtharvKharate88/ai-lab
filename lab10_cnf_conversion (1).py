import re

def eliminate_biconditional(expr):
    while '<->' in expr:
        match = re.search(r'\(([^()]+)<->([^()]+)\)', expr)
        if match:
            left, right = match.group(1).strip(), match.group(2).strip()
            replacement = f'(({left}->{right})^({right}->{left}))'
            expr = expr[:match.start()] + replacement + expr[match.end():]
        else:
            break
    return expr

def eliminate_implication(expr):
    while '->' in expr:
        match = re.search(r'\(([^()]+)->([^()]+)\)', expr)
        if match:
            left, right = match.group(1).strip(), match.group(2).strip()
            replacement = f'(~{left}v{right})'
            expr = expr[:match.start()] + replacement + expr[match.end():]
        else:
            break
    return expr

def move_negation_inward(expr):
    changed = True
    while changed:
        changed = False
        match = re.search(r'~\(([^()]+)\^([^()]+)\)', expr)
        if match:
            left, right = match.group(1), match.group(2)
            expr = expr[:match.start()] + f'(~{left}v~{right})' + expr[match.end():]
            changed = True
            continue
        match = re.search(r'~\(([^()]+)v([^()]+)\)', expr)
        if match:
            left, right = match.group(1), match.group(2)
            expr = expr[:match.start()] + f'(~{left}^~{right})' + expr[match.end():]
            changed = True
            continue
        match = re.search(r'~~([A-Za-z])', expr)
        if match:
            expr = expr[:match.start()] + match.group(1) + expr[match.end():]
            changed = True
    return expr

def distribute_or_over_and(expr):
    match = re.search(r'\(([^()]+)v\(([^()]+)\^([^()]+)\)\)', expr)
    if match:
        a, b, c = match.group(1), match.group(2), match.group(3)
        return expr[:match.start()] + f'({a}v{b})^({a}v{c})' + expr[match.end():]
    match = re.search(r'\(\(([^()]+)\^([^()]+)\)v([^()]+)\)', expr)
    if match:
        a, b, c = match.group(1), match.group(2), match.group(3)
        return expr[:match.start()] + f'({a}v{c})^({b}v{c})' + expr[match.end():]
    return expr

def to_cnf(expr):
    print(f"Original       : {expr}")
    expr = eliminate_biconditional(expr)
    print(f"Eliminate <->  : {expr}")
    expr = eliminate_implication(expr)
    print(f"Eliminate ->   : {expr}")
    expr = move_negation_inward(expr)
    print(f"Move ~ inward  : {expr}")
    prev = None
    while prev != expr:
        prev = expr
        expr = distribute_or_over_and(expr)
    print(f"CNF            : {expr}")
    return expr

formula = '(A->(BvC))'
to_cnf(formula)
