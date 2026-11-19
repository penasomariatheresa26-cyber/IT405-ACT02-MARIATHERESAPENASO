def my_and(a, b):
    return (a, b) == (True, True)


def my_or(a, b):
    return (a, b) != (False, False)


def my_not(a):
    return a == False  # noqa: E712


def my_implies(a, b):
    return (a, b) != (True, False)


def evaluate(expr):
    if isinstance(expr, bool):
        return expr
    op = expr[0]
    if op == 'not':
        return my_not(evaluate(expr[1]))
    left, right = evaluate(expr[1]), evaluate(expr[2])
    if op == 'and':
        return my_and(left, right)
    if op == 'or':
        return my_or(left, right)
    if op == 'implies':
        return my_implies(left, right)
    raise ValueError('unknown operator: %r' % (op,))