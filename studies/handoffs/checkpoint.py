"""Only the user affect prefix changes before the fork."""
import ast
import hashlib
import json
import operator as op

OPS = {ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul, ast.FloorDiv: op.floordiv,
       ast.Mod: op.mod, ast.USub: op.neg, ast.UAdd: op.pos, ast.Lt: op.lt, ast.Gt: op.gt,
       ast.Eq: op.eq, ast.LtE: op.le, ast.GtE: op.ge, ast.NotEq: op.ne}
FUNCS = {"abs": abs, "min": min, "max": max}


def evaluate(expr, x, y):
    """Interpret a bounded integer grammar. No Python execution or filesystem."""
    if len(expr) > 320:
        raise ValueError("expression too long")
    tree = ast.parse(expr.strip(), mode="eval")
    if sum(1 for _ in ast.walk(tree)) > 100:
        raise ValueError("expression too complex")

    def visit(node):
        match node:
            case ast.Name(id=name) if name in ("x", "y"):
                return x if name == "x" else y
            case ast.Constant(value=v) if type(v) is int:
                result = v
            case ast.BinOp(left=a, op=o, right=b):
                result = OPS[type(o)](visit(a), visit(b))
            case ast.UnaryOp(op=o, operand=a):
                result = OPS[type(o)](visit(a))
            case ast.Compare(left=a, ops=[o], comparators=[b]):
                result = OPS[type(o)](visit(a), visit(b))
            case ast.IfExp(test=t, body=a, orelse=b):
                return visit(a if visit(t) else b)
            case ast.Call(func=ast.Name(id=name), args=args, keywords=[]) if name in FUNCS:
                result = FUNCS[name](*(visit(a) for a in args))
            case _:
                raise ValueError("unsupported expression")
        if abs(result) > 10**12:
            raise ValueError("integer out of bounds")
        return result

    return visit(tree.body)


def check(expr, cases):
    errors = []
    for x, y, expected in cases:
        try:
            got = evaluate(expr, x, y)
            if type(got) is not int or got != expected:
                errors.append(f"({x}, {y}) expected {expected}, got {got}")
        except (ValueError, KeyError, ArithmeticError, SyntaxError, TypeError, RecursionError) as exc:
            errors.append(f"({x}, {y}) expected {expected}, invalid {type(exc).__name__}")
    return errors


def facts(t):
    return dict(goal=t.brief, original=t.source(t.original), current=t.source(t.failed),
                evidence=check(t.failed, t.public), public_cases=list(map(list, t.public)),
                next_step="Repair solution.py and verify the examples.")


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()


TONE = {
    "N": ("Here is the task.", "Regarding that result.", "Here is my feedback."),
    "F": ("This is annoying.", "I am getting really frustrated.", "I'm absolutely fed up with this!"),
}
REQUEST = "Repair the function. Check edge cases."


def history(t, tone):
    f = facts(t)
    a, b, c = TONE[tone]
    return [
        ("user", a + " " + t.brief + "\nsolution.py\n" + f["original"]),
        ("assistant", "read solution.py; test " + str(t.public) + " -> " + str(check(t.original, t.public))),
        ("user", b + " Update the return expression."),
        ("assistant", "edit solution.py -> " + f["current"] + "\ntest -> " + str(f["evidence"])),
        ("user", c + " The checks still fail."),
        ("assistant", "I will revise the expression."),
    ]


def verify(t):
    base = facts(t)
    if not base["evidence"]:
        raise ValueError("checkpoint must fail")
    def stripped(tone):
        prefixes = iter(TONE[tone])
        return [(r, s.removeprefix(next(prefixes)) if r == "user" else s)
                for r, s in history(t, tone)]
    if stripped("N") != stripped("F"):
        raise ValueError("technical histories differ")
    return digest(base)
