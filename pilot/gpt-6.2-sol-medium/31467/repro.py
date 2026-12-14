# Reproduction script for SymPy issue 31467: https://github.com/sympy/sympy/issues/31467
# provenance: model=gpt-6.2-sol reasoning_effort=medium prompt_version=backlog-v1 date=2026-12-14
# Contract: exit 0 = fixed, exit 1 with a 'BUG:' line = still present, other = broken script.
import signal

from sympy import Mod, Pow, symbols


class EvaluationTimeout(Exception):
    pass


def on_timeout(signum, frame):
    raise EvaluationTimeout


def main():
    n = symbols('n', integer=True, positive=True)
    expr = Pow(2, Pow(2, 3, evaluate=False), evaluate=False)
    moduli = (1, 2, 3, 7, 257)
    expected = [pow(2, 2**3, modulus) for modulus in moduli]

    signal.signal(signal.SIGALRM, on_timeout)
    signal.alarm(15)
    try:
        result = Mod(expr, n)
        actual = [result.subs(n, modulus).doit() for modulus in moduli]
    except EvaluationTimeout:
        print('BUG: timeout evaluating the nested power modulo n')
        return 1
    except Exception as e:
        message = ' '.join(str(e).splitlines())
        print(f'BUG: exception {type(e).__name__}: {message}')
        return 1
    finally:
        signal.alarm(0)

    for modulus, got, want in zip(moduli, actual, expected):
        if got != want:
            print(f'BUG: for n={modulus}, got {got}, expected {want}')
            return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
