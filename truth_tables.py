from itertools import product
import importlib
from logic_ops import evaluate

E1_TUPLE = ('and', 'p', ('or', 'q', 'r'))
E2_TUPLE = ('or', ('and', 'p', 'q'), ('and', 'p', 'r'))


def assignments(variables):
    return [
        dict(zip(variables, combo))
        for combo in product([False, True], repeat=len(variables))
    ]


def fill(expr, s):
    if isinstance(expr, str):
        return s[expr]
    if isinstance(expr, bool):
        return expr
    return tuple([expr[0]] + [fill(x, s) for x in expr[1:]])


def truth_table(expr, variables):
    print('  '.join('%-5s' % v for v in variables) + ' | value')
    for s in assignments(variables):
        print(
            '  '.join('%-5s' % s[v] for v in variables)
            + ' | %s' % evaluate(fill(expr, s))
        )


def equivalent(expr1, expr2, variables):
    return all(
        evaluate(fill(expr1, s)) == evaluate(fill(expr2, s))
        for s in assignments(variables)
    )


def classify(expr, variables):
    vals = [evaluate(fill(expr, s)) for s in assignments(variables)]
    if all(vals):
        return 'tautology'
    if not any(vals):
        return 'contradiction'
    return 'contingency'


def witness(expr1, expr2, variables):
    for s in assignments(variables):
        if evaluate(fill(expr1, s)) != evaluate(fill(expr2, s)):
            return ', '.join('%s=%s' % (v, s[v]) for v in sorted(variables))
    return 'none'


def variables_of(expr):
    if isinstance(expr, str):
        return {expr}
    if isinstance(expr, bool):
        return set()
    return set().union(*(variables_of(x) for x in expr[1:]))


def equivalent_complete(expr1, expr2):
    names = sorted(variables_of(expr1) | variables_of(expr2))
    return equivalent(expr1, expr2, names)


if __name__ == '__main__':
    print('STEP 2 -- count is 2 to the power n')
    for n in (1, 2, 3, 4):
        names = ['v%d' % i for i in range(n)]
        print('  n=%d: %d rows (2^%d = %d)' % (n, len(assignments(names)), n, 2 ** n))
    print()

    print('STEP 4 -- p or not p')
    truth_table(('or', 'p', ('not', 'p')), ['p'])
    print('->', classify(('or', 'p', ('not', 'p')), ['p']), '(true on every row)')
    print()

    print('STEP 4 -- p and not p')
    truth_table(('and', 'p', ('not', 'p')), ['p'])
    print('->', classify(('and', 'p', ('not', 'p')), ['p']), '(false on every row)')
    print()

    dm1 = ('not', ('and', 'p', 'q'))
    dm2 = ('or', ('not', 'p'), ('not', 'q'))
    print('STEP 6 -- De Morgan: not (p and q)')
    truth_table(dm1, ['p', 'q'])
    print('STEP 6 -- (not p) or (not q)')
    truth_table(dm2, ['p', 'q'])
    print('equivalent:', equivalent(dm1, dm2, ['p', 'q']))
    print()

    im1 = ('implies', 'p', 'q')
    im2 = ('or', ('not', 'p'), 'q')
    print('STEP 7 -- p implies q')
    truth_table(im1, ['p', 'q'])
    print('STEP 7 -- not p or q')
    truth_table(im2, ['p', 'q'])
    print('equivalent:', equivalent(im1, im2, ['p', 'q']))
    print()

    P = importlib.import_module('IT405_A02_2310115-2')
    print('STEP 8 -- E1=%s and E2=%s over %s' % (P.E1, P.E2, P.VARIABLES))
    print('E1:')
    truth_table(E1_TUPLE, P.VARIABLES)
    print('E2:')
    truth_table(E2_TUPLE, P.VARIABLES)
    print(
        'equivalent:',
        equivalent(E1_TUPLE, E2_TUPLE, P.VARIABLES),
        '| differing row:',
        witness(E1_TUPLE, E2_TUPLE, P.VARIABLES),
    )
    print()

    a = ('or', 'p', 'q')
    b = ('or', 'p', ('or', 'q', 'r'))
    print('STEP 9 -- equivalent(%s, %s, [p, q])' % (a, b))
    try:
        print('->', equivalent(a, b, ['p', 'q']))
    except KeyError as e:
        print('-> KeyError: %s (r was never given a value)' % e)
    names = sorted(variables_of(a) | variables_of(b))
    print(
        'with fix over %s:' % names,
        equivalent_complete(a, b),
        '| differing row:',
        witness(a, b, names),
    )