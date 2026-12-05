"""Synthetic nominal-label agreement demonstration; no client data."""
from collections import Counter

def kappa(a, b):
    if len(a) != len(b) or not a:
        raise ValueError("Equal non-empty label sequences required")
    n = len(a)
    observed = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    expected = sum(ca[k] * cb[k] for k in ca.keys() | cb.keys()) / n**2
    if expected == 1:
        raise ValueError("Kappa undefined for degenerate marginals")
    return observed, (observed - expected) / (1 - expected)

if __name__ == "__main__":
    a = ["pass", "pass", "fail", "fail", "pass", "fail", "pass", "fail"]
    b = ["pass", "fail", "fail", "fail", "pass", "fail", "pass", "fail"]
    agreement, score = kappa(a, b)
    print(f"Agreement: {agreement:.1%}; Cohen's kappa: {score:.3f}")
    # Expected: 87.5%; 0.750. Small illustrative sample, not production evidence.
