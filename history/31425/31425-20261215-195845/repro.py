from sympy.physics.quantum import Bra, InnerProduct, Ket


def check(bra, ket, invalid):
    try:
        product = InnerProduct(bra, ket)
    except TypeError as exc:
        if invalid is None:
            raise
        bad, good = (bra, ket) if invalid == "bra" else (ket, bra)
        message = str(exc)
        if str(bad) in message and str(good) not in message:
            return
        return f"TypeError: {message}, expected to identify the invalid {invalid} {bad!r}"

    if invalid is not None:
        return f"gave {product!r}, expected TypeError for the invalid {invalid}"
    if (product.bra, product.ket) != (bra, ket):
        return f"gave {product!r}, expected operands {(bra, ket)!r}"


b = Bra("valid-bra")
k = Ket("valid-ket")
cases = [
    ("string as bra", "invalid-bra", k, "bra"),
    ("ket as bra", Ket("left"), k, "bra"),
    ("string as ket", b, "invalid-ket", "ket"),
    ("bra as ket", b, Bra("right"), "ket"),
    ("valid bra and ket", b, k, None),
]

failed = False
for name, bra, ket, invalid in cases:
    try:
        detail = check(bra, ket, invalid)
        kind = "wrong-result"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    if detail is None:
        print(f"OK [{name}]")
    else:
        failed = True
        detail = " ".join(detail.splitlines())[:500]
        print(f"BUG [{name}] {kind}: {detail}")

raise SystemExit(int(failed))
